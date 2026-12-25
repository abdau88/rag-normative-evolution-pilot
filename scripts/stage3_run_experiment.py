"""
Tahap 3 - Eksekusi eksperimen pilot study RAG (3 kondisi) pada 45 soal benchmark.

Kondisi (system prompt & template prompt user IDENTIK untuk ketiganya):
  a) vanilla_rag    : dense retrieval (cosine similarity), top_k = 5
  b) hybrid_rag     : BM25 + dense, digabung Reciprocal Rank Fusion (k = 60), top_k = 5
  c) oracle_context : tanpa retriever; teks utuh pasal/SK dari clean_2025.md sesuai gold_clauses

Batasan metodologis (sengaja TIDAK ada): filter/boosting tahun atau versi, reranker, query rewriting,
rule khusus, atau penilaian jawaban. Tag sumber file (clean_2020.md / clean_2025.md) dan label pasal
hanya dicatat di log; tidak dipakai untuk retrieval dan tidak ditambahkan ke teks konteks.

Pemakaian:
  python scripts/stage3_run_experiment.py                  # jalankan semua (resume dari cache jika ada)
  python scripts/stage3_run_experiment.py --retrieval-only # hanya retrieval, tanpa memanggil LLM
  python scripts/stage3_run_experiment.py --limit 3        # uji coba 3 soal pertama

Konfigurasi LLM (environment atau file .env di root proyek):
  LLM_PROVIDER      openrouter | gemini   (default: openrouter jika OPENROUTER_API_KEY ada, selain itu gemini)
  OPENROUTER_API_KEY / GEMINI_API_KEY
  LLM_MODEL         default openrouter: google/gemma-4-31b-it:free ; default gemini: gemini-2.5-flash
  LLM_MIN_INTERVAL  jeda minimum antarpanggilan (detik, default 4)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import platform
import re
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
try:  # muat .env sebelum konstanta yang membaca environment
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
except ImportError:
    pass
CLEAN = ROOT / "data" / "clean"
BENCH = ROOT / "benchmarks" / "questions_45.json"
OUT = ROOT / "outputs"
CACHE = OUT / "stage3_llm_cache.json"

CORPUS_FILES = ["clean_2020.md", "clean_2025.md"]
CHUNK_SIZE = 1800
CHUNK_OVERLAP = 300
TOP_K = 5
RRF_K = 60
EMBED_MODEL = "intfloat/multilingual-e5-small"
E5_QUERY_PREFIX = "query: "      # format input yang diwajibkan model E5 (bukan query rewriting)
E5_PASSAGE_PREFIX = "passage: "
TEMPERATURE = 0.0
MAX_TOKENS = int(os.environ.get("LLM_MAX_TOKENS", "8192"))  # batas output (termasuk token reasoning)
CONTEXT_SEPARATOR = "\n\n---\n\n"

SYSTEM_PROMPT = (
    "Anda adalah asisten informasi akademik Politeknik Negeri Cilacap. Jawablah pertanyaan mahasiswa "
    "secara jelas, ringkas, dan akurat hanya berdasarkan konteks dokumen yang diberikan. Jika informasi "
    "tidak tersedia di dalam konteks, katakan secara jujur bahwa informasi tersebut tidak ditemukan."
)
USER_TEMPLATE = "Konteks:\n{context}\n\nPertanyaan: {question}"

CONDITIONS = ["vanilla_rag", "hybrid_rag", "oracle_context"]


# ---------------------------------------------------------------------------------------------
# Korpus & chunking
# ---------------------------------------------------------------------------------------------
def section_marks(text: str) -> list[tuple[int, str]]:
    """Posisi awal tiap bagian (SK / Pasal N) - HANYA untuk anotasi log."""
    marks = [(m.start(), "SK") for m in re.finditer(r"^## Keputusan Direktur", text, re.M)]
    marks += [(m.start(), f"Ps{m.group(1)}") for m in re.finditer(r"^#### Pasal (\d+) ", text, re.M)]
    return sorted(marks)


def build_chunks() -> list[dict]:
    chunks = []
    step = CHUNK_SIZE - CHUNK_OVERLAP
    for fname in CORPUS_FILES:
        text = (CLEAN / fname).read_text(encoding="utf-8")
        year = "2020" if "2020" in fname else "2025"
        marks = section_marks(text)
        idx, start = 0, 0
        while start < len(text):
            end = min(start + CHUNK_SIZE, len(text))
            active = [lab for pos, lab in marks if pos <= start][-1:]
            inside = [lab for pos, lab in marks if start < pos < end]
            labels = list(dict.fromkeys(active + inside)) or ["(judul dokumen)"]
            chunks.append({
                "chunk_id": f"{fname}#{idx}",
                "source_file": fname,
                "chunk_index": idx,
                "char_start": start,
                "char_end": end,
                "sections": [f"{year}:{lab}" for lab in labels],
                "text": text[start:end],
            })
            if end == len(text):
                break
            idx += 1
            start += step
    return chunks


def tokenize(s: str) -> list[str]:
    return re.findall(r"\w+", s.lower())


# ---------------------------------------------------------------------------------------------
# Oracle context
# ---------------------------------------------------------------------------------------------
def oracle_blocks(text_2025: str) -> dict[str, str]:
    blocks = {}
    s = text_2025.index("## Keputusan Direktur")
    blocks["2025:SK"] = text_2025[s:text_2025.index("\n---\n", s)].strip()
    heads = list(re.finditer(r"^#{1,4} .*$", text_2025, re.M))
    for k, h in enumerate(heads):
        m = re.match(r"^#### Pasal (\d+) ", h.group(0))
        if m:
            end = heads[k + 1].start() if k + 1 < len(heads) else len(text_2025)
            blocks[f"2025:Ps{m.group(1)}"] = text_2025[h.start():end].strip()
    return blocks


# ---------------------------------------------------------------------------------------------
# LLM
# ---------------------------------------------------------------------------------------------
class GeminiLLM:
    def __init__(self, model: str, min_interval: float):
        from google import genai
        from google.genai import types
        key = os.environ.get("GEMINI_API_KEY")
        if not key:
            sys.exit("GEMINI_API_KEY tidak ditemukan (environment atau .env).")
        self.client = genai.Client(api_key=key)
        self.types = types
        self.model = model
        self.min_interval = min_interval
        self._last = 0.0

    def generate(self, user_prompt: str) -> dict:
        cfg = self.types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT, temperature=TEMPERATURE)
        for attempt in range(8):
            wait = self.min_interval - (time.time() - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = time.time()
            try:
                r = self.client.models.generate_content(model=self.model, contents=user_prompt, config=cfg)
                cand = r.candidates[0] if r.candidates else None
                um = r.usage_metadata
                return {
                    "text": r.text,
                    "finish_reason": str(cand.finish_reason) if cand else None,
                    "model_version": getattr(r, "model_version", None),
                    "usage": {
                        "prompt_tokens": getattr(um, "prompt_token_count", None),
                        "output_tokens": getattr(um, "candidates_token_count", None),
                        "thinking_tokens": getattr(um, "thoughts_token_count", None),
                        "total_tokens": getattr(um, "total_token_count", None),
                    } if um else None,
                    "attempts": attempt + 1,
                    "timestamp": dt.datetime.now().isoformat(timespec="seconds"),
                }
            except Exception as e:  # rate limit / server error -> backoff
                delay = min(120, 5 * 2 ** attempt)
                print(f"    ! {type(e).__name__}: {str(e)[:160]} -> retry dalam {delay}s", flush=True)
                time.sleep(delay)
        return {"text": None, "error": "gagal setelah 8 percobaan",
                "timestamp": dt.datetime.now().isoformat(timespec="seconds")}


class OpenRouterLLM:
    """OpenRouter (API kompatibel OpenAI): system + user message, temperature=0."""
    URL = "https://openrouter.ai/api/v1/chat/completions"

    def __init__(self, model: str, min_interval: float):
        import requests
        self.requests = requests
        self.key = os.environ.get("OPENROUTER_API_KEY")
        if not self.key:
            sys.exit("OPENROUTER_API_KEY tidak ditemukan (environment atau .env).")
        self.model = model
        self.min_interval = min_interval
        self._last = 0.0

    def generate(self, user_prompt: str) -> dict:
        body = {"model": self.model, "temperature": TEMPERATURE, "max_tokens": MAX_TOKENS,
                "messages": [{"role": "system", "content": SYSTEM_PROMPT},
                             {"role": "user", "content": user_prompt}]}
        headers = {"Authorization": f"Bearer {self.key}", "Content-Type": "application/json",
                   "X-Title": "pilot-study-rag"}
        for attempt in range(8):
            wait = self.min_interval - (time.time() - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = time.time()
            try:
                r = self.requests.post(self.URL, headers=headers, json=body, timeout=180)
                data = r.json()
                if r.status_code != 200 or "choices" not in data:
                    raise RuntimeError(f"HTTP {r.status_code}: {json.dumps(data)[:300]}")
                ch = data["choices"][0]
                text = ch["message"].get("content")
                if not text:
                    raise RuntimeError(f"jawaban kosong (finish_reason={ch.get('finish_reason')})")
                u = data.get("usage") or {}
                return {
                    "text": text,
                    "finish_reason": ch.get("finish_reason"),
                    "model_version": data.get("model"),
                    "provider": data.get("provider"),
                    "generation_id": data.get("id"),
                    "usage": {"prompt_tokens": u.get("prompt_tokens"), "output_tokens": u.get("completion_tokens"),
                              "total_tokens": u.get("total_tokens")},
                    "attempts": attempt + 1,
                    "timestamp": dt.datetime.now().isoformat(timespec="seconds"),
                }
            except Exception as e:
                msg = str(e)
                if "HTTP 402" in msg:
                    sys.exit(f"Kredit OpenRouter tidak cukup: {msg[:250]}\nHasil yang sudah ada tersimpan di cache.")
                if "HTTP 429" in msg and "per-day" in msg.lower():
                    sys.exit(f"Kuota harian OpenRouter habis: {msg[:200]}\nJalankan ulang besok; hasil tersimpan di cache.")
                delay = min(120, 5 * 2 ** attempt)
                print(f"    ! {type(e).__name__}: {msg[:200]} -> retry dalam {delay}s", flush=True)
                time.sleep(delay)
        return {"text": None, "error": "gagal setelah 8 percobaan",
                "timestamp": dt.datetime.now().isoformat(timespec="seconds")}


# ---------------------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--retrieval-only", action="store_true")
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()

    try:
        from dotenv import load_dotenv
        load_dotenv(ROOT / ".env")
    except ImportError:
        pass
    provider = os.environ.get("LLM_PROVIDER") or ("openrouter" if os.environ.get("OPENROUTER_API_KEY") else "gemini")
    llm_model = os.environ.get("LLM_MODEL") or ("google/gemma-4-31b-it:free" if provider == "openrouter"
                                                else "gemini-2.5-flash")
    min_interval = float(os.environ.get("LLM_MIN_INTERVAL", "4"))

    questions = json.loads(BENCH.read_text(encoding="utf-8"))[: args.limit]
    chunks = build_chunks()
    texts = [c["text"] for c in chunks]
    per_file = ", ".join(f + "=" + str(sum(c["source_file"] == f for c in chunks)) for f in CORPUS_FILES)
    print(f"Chunk: {len(chunks)} ({per_file})")

    # Dense
    from sentence_transformers import SentenceTransformer
    embedder = SentenceTransformer(EMBED_MODEL, device="cpu")
    P = embedder.encode([E5_PASSAGE_PREFIX + t for t in texts], normalize_embeddings=True,
                        batch_size=16, show_progress_bar=False)
    Q = embedder.encode([E5_QUERY_PREFIX + q["question"] for q in questions], normalize_embeddings=True,
                        show_progress_bar=False)
    dense_scores = Q @ P.T

    # BM25
    from rank_bm25 import BM25Okapi
    bm25 = BM25Okapi([tokenize(t) for t in texts])

    oracle = oracle_blocks((CLEAN / "clean_2025.md").read_text(encoding="utf-8"))
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    llm_cls = OpenRouterLLM if provider == "openrouter" else GeminiLLM
    llm = None if args.retrieval_only else llm_cls(llm_model, min_interval)

    results = []
    for qi, q in enumerate(questions):
        ds = dense_scores[qi]
        dense_rank = np.argsort(-ds)
        bs = bm25.get_scores(tokenize(q["question"]))
        bm25_rank = np.argsort(-bs)
        d_pos = {int(c): r + 1 for r, c in enumerate(dense_rank)}
        b_pos = {int(c): r + 1 for r, c in enumerate(bm25_rank)}
        rrf = {c: 1 / (RRF_K + d_pos[c]) + 1 / (RRF_K + b_pos[c]) for c in range(len(chunks))}
        hybrid_rank = sorted(rrf, key=lambda c: -rrf[c])

        def entry(rank, c, extra):
            ch = chunks[c]
            return {"rank": rank, "chunk_id": ch["chunk_id"], "source_file": ch["source_file"],
                    "chunk_index": ch["chunk_index"], "sections": ch["sections"], **extra}

        vanilla = [entry(r + 1, int(c), {"dense_cosine": round(float(ds[c]), 6)})
                   for r, c in enumerate(dense_rank[:TOP_K])]
        hybrid = [entry(r + 1, c, {"rrf_score": round(rrf[c], 6), "dense_rank": d_pos[c],
                                   "dense_cosine": round(float(ds[c]), 6), "bm25_rank": b_pos[c],
                                   "bm25_score": round(float(bs[c]), 6)})
                  for r, c in enumerate(hybrid_rank[:TOP_K])]

        contexts = {
            "vanilla_rag": CONTEXT_SEPARATOR.join(texts[int(c)] for c in dense_rank[:TOP_K]),
            "hybrid_rag": CONTEXT_SEPARATOR.join(texts[c] for c in hybrid_rank[:TOP_K]),
            "oracle_context": CONTEXT_SEPARATOR.join(oracle[g] for g in q["gold_clauses"]),
        }
        answers = {}
        print(f"[{q['id']}] {q['question'][:70]}", flush=True)
        for cond in CONDITIONS:
            prompt = USER_TEMPLATE.format(context=contexts[cond], question=q["question"])
            key = f"{q['id']}|{cond}|{llm_model}"
            if args.retrieval_only:
                answers[cond] = None
                continue
            if key in cache and cache[key].get("text") is not None and cache[key].get("prompt") == prompt:
                answers[cond] = cache[key]
            else:
                out = llm.generate(prompt)
                out["prompt"] = prompt
                cache[key] = out
                CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
                answers[cond] = out
                print(f"   {cond}: {(out.get('text') or out.get('error'))[:90]!r}", flush=True)

        results.append({
            **q,
            "retrieval": {"vanilla_rag": vanilla, "hybrid_rag": hybrid,
                          "oracle_context": {"gold_clauses": q["gold_clauses"]}},
            "context_sent": contexts,
            "answers": {c: (None if a is None else {k: v for k, v in a.items() if k != "prompt"})
                        for c, a in answers.items()},
        })

    import rank_bm25, sentence_transformers, torch
    returned_versions = sorted({a["model_version"] for r in results for a in r["answers"].values()
                                if a and a.get("model_version")})
    meta = {
        "run_timestamp": dt.datetime.now().isoformat(timespec="seconds"),
        "mode": "retrieval_only" if args.retrieval_only else "full",
        "n_questions": len(questions),
        "embedding_model": EMBED_MODEL,
        "embedding_input_format": {"query_prefix": E5_QUERY_PREFIX, "passage_prefix": E5_PASSAGE_PREFIX,
                                   "normalize_embeddings": True, "similarity": "cosine (dot product of L2-normalized vectors)"},
        "llm_provider": {"openrouter": "OpenRouter (chat/completions, kompatibel OpenAI)",
                         "gemini": "Google Gemini API (google-genai SDK)"}[provider],
        "llm_upstream_providers_returned": sorted({a["provider"] for r in results for a in r["answers"].values()
                                                   if a and a.get("provider")}),
        "llm_model_requested": llm_model,
        "llm_model_version_returned": returned_versions,
        "llm_temperature": TEMPERATURE,
        "llm_max_tokens": MAX_TOKENS,
        "llm_other_params": "default (top_p, reasoning/thinking tidak diatur)",
        "system_prompt": SYSTEM_PROMPT,
        "user_prompt_template": USER_TEMPLATE,
        "context_separator": CONTEXT_SEPARATOR,
        "corpus_files": CORPUS_FILES,
        "chunking": {"method": "fixed-size karakter, per file (tidak melintasi batas file)",
                     "chunk_size_chars": CHUNK_SIZE, "overlap_chars": CHUNK_OVERLAP,
                     "n_chunks_total": len(chunks),
                     "n_chunks_per_file": {f: sum(c["source_file"] == f for c in chunks) for f in CORPUS_FILES}},
        "retrieval": {"top_k": TOP_K, "vanilla_rag": "dense cosine",
                      "hybrid_rag": f"BM25Okapi (rank_bm25 default k1=1.5, b=0.75; tokenisasi \\w+ lowercase) "
                                    f"+ dense, Reciprocal Rank Fusion k={RRF_K} atas seluruh chunk",
                      "oracle_context": "teks utuh blok SK/Pasal dari clean_2025.md sesuai gold_clauses, urutan sesuai daftar"},
        "not_used": ["filter tahun/versi", "metadata boosting", "reranker", "query rewriting", "rule khusus"],
        "versions": {"python": platform.python_version(), "sentence_transformers": sentence_transformers.__version__,
                     "torch": torch.__version__, "rank_bm25": getattr(rank_bm25, "__version__", "n/a"),
                     },
    }
    raw = {"metadata": meta, "chunks": chunks, "results": results}
    suffix = "_retrieval_only" if args.retrieval_only else ""
    (OUT / f"stage3_raw_results{suffix}.json").write_text(json.dumps(raw, ensure_ascii=False, indent=1), encoding="utf-8")
    write_review(raw, OUT / f"stage3_review_sheet{suffix}.md")
    print("Selesai.")


def composition(ret: list[dict]) -> str:
    n20 = sum(r["source_file"] == "clean_2020.md" for r in ret)
    secs = []
    for r in ret:
        for s in r["sections"]:
            if s not in secs:
                secs.append(s)
    order = " → ".join("#" + str(r["rank"]) + " " + r["source_file"][6:10] + "["
                       + ", ".join(x.split(":")[1] for x in r["sections"]) + "]" for r in ret)
    return (f"2020: **{n20}** chunk · 2025: **{len(ret) - n20}** chunk  \n"
            f"Bagian tertangkap: {', '.join(secs)}  \n"
            f"Urutan: {order}")


def write_review(raw: dict, path: Path) -> None:
    m = raw["metadata"]
    L = ["# Tahap 3 — Review Sheet (Evaluasi Blind)", "",
         f"- Waktu eksekusi: {m['run_timestamp']} · Mode: {m['mode']}",
         f"- Embedding: `{m['embedding_model']}` · LLM: `{m['llm_model_requested']}` "
         f"(versi dilaporkan API: {', '.join(m['llm_model_version_returned']) or '-'}) · temperature={m['llm_temperature']}",
         f"- Chunking: {m['chunking']['chunk_size_chars']} karakter, overlap {m['chunking']['overlap_chars']} · "
         f"total {m['chunking']['n_chunks_total']} chunk {m['chunking']['n_chunks_per_file']} · top_k={m['retrieval']['top_k']}",
         "- Label bagian (mis. `2025:Ps18`) adalah anotasi log berdasarkan posisi chunk di file; tidak dikirim ke LLM.",
         "- Lembar ini hanya memuat keluaran mentah; tidak ada penilaian benar/salah.", ""]
    for r in raw["results"]:
        L += ["---", "", f"## {r['id']} · {r['cluster']} — {r['cluster_name']}", "",
              f"**Pertanyaan:** {r['question']}", "",
              f"**Gold clauses (oracle):** {', '.join(r['gold_clauses'])}", "",
              "**Top-5 Vanilla (dense):**  ", composition(r["retrieval"]["vanilla_rag"]), "",
              "**Top-5 Hybrid (BM25+dense, RRF):**  ", composition(r["retrieval"]["hybrid_rag"]), ""]
        for cond, label in [("vanilla_rag", "Jawaban Vanilla RAG"), ("hybrid_rag", "Jawaban Hybrid RAG"),
                            ("oracle_context", "Jawaban Oracle Context")]:
            a = r["answers"].get(cond)
            txt = "(belum dijalankan — mode retrieval-only)" if a is None else (a.get("text") or f"ERROR: {a.get('error')}")
            L += [f"### {label}", "", txt.strip(), ""]
    path.write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    main()
