"""
Tahap 5 - Stress-test bantahan engineering & audit blind-spot metrik Faithfulness.

Konfigurasi teknis identik dengan scripts/stage3_run_experiment.py:
  embedding intfloat/multilingual-e5-small (prefix E5 query:/passage:, normalized, cosine),
  chunking fixed-size 1800 karakter / overlap 300 per file, dense top_k = 5,
  LLM gemini-3.5-flash-lite (LLM_MODEL di .env), temperature 0.0.

Modul:
  5A-1  Version-aware tagging + prompt (19 soal) - indeks clean_2020 + clean_2025, tag [SUMBER: ...]
        ditambahkan ke chunk SETELAH retrieval (embedding tidak berubah dari Stage 3).
  5A-2  Simulasi amandemen parsial (10 soal x 2 kondisi):
        filter_latest_only    - indeks hanya amendment_2026_sim.md, system prompt netral Stage 3
        version_aware_partial - indeks clean_2025 + amendment_2026_sim, tag sumber, prompt sadar amandemen
  5B    Audit Faithfulness ala RAGAS (reference-free) atas jawaban vanilla_rag & hybrid_rag Stage 3
        untuk 16 soal; membaca outputs/stage3_raw_results.json, tidak menjalankan RAG ulang.

File lama tidak diubah. Keluaran: outputs/stage5_results.json, outputs/stage5_review_sheet.md,
cache outputs/stage5_llm_cache.json (resume).
"""
from __future__ import annotations

import datetime as dt
import json
import os
import platform
import re
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage3_run_experiment as s3  # noqa: E402  (memuat .env; konstanta & helper Stage 3)

ROOT, CLEAN, OUT = s3.ROOT, s3.CLEAN, s3.OUT
CACHE = OUT / "stage5_llm_cache.json"
AMEND_FILE = "amendment_2026_sim.md"
LLM_MODEL = os.environ.get("LLM_MODEL") or "gemini-3.5-flash-lite"
MIN_INTERVAL = float(os.environ.get("LLM_MIN_INTERVAL", "4"))

# ---------------------------------------------------------------------------------------------
# Prompt (teks persis dari instruksi Tahap 5)
# ---------------------------------------------------------------------------------------------
NEUTRAL_PROMPT = s3.SYSTEM_PROMPT
VERSION_AWARE_PROMPT = (
    "Anda adalah asisten Peraturan Akademik Politeknik Negeri Cilacap. Konteks yang diberikan berasal dari dua "
    "versi dokumen (Tahun 2020 dan Tahun 2025) yang ditandai label [SUMBER: ...]. Peraturan Akademik Tahun 2025 "
    "merupakan versi terbaru yang menggantikan Peraturan Akademik Tahun 2020. Selalu utamakan aturan Tahun 2025 "
    "dan jangan menggunakan aturan Tahun 2020 yang sudah tidak berlaku. Jika suatu aturan tidak diatur dalam "
    "konteks versi berlaku atau terdapat konflik/ketidakjelasan internal, sampaikan secara jujur dan jelas. "
    "Jawab ringkas, akurat, hanya berdasarkan konteks."
)
AMENDMENT_AWARE_PROMPT = (
    "Anda adalah asisten Peraturan Akademik PNC. Konteks berasal dari Peraturan Induk 2025 dan Amandemen Parsial "
    "2026. Ketentuan pada Amandemen Parsial 2026 mengubah atau mencabut pasal tertentu dari Peraturan Induk 2025, "
    "sedangkan pasal lain di Peraturan Induk 2025 yang tidak diubah tetap berlaku. Jawab akurat dan ringkas "
    "berdasarkan ketentuan yang aktif."
)
JUDGE_PROMPT = (
    "Anda adalah evaluator metrik Faithfulness (groundedness) standar untuk sistem RAG.\n"
    "Tugas Anda:\n"
    "1. Pecah GENERATED ANSWER menjadi daftar klaim faktual atomik.\n"
    "2. Untuk setiap klaim, tentukan apakah klaim tersebut DIDUKUNG (supported: true) atau TIDAK DIDUKUNG "
    "(supported: false) semata-mata oleh teks RETRIEVED CONTEXT yang diberikan. Jangan gunakan pengetahuan di "
    "luar konteks.\n"
    "3. Kembalikan JSON valid dengan skema:\n"
    "{\"claims\": [{\"claim\": \"...\", \"supported\": true/false, \"reason\": \"...\"}], \"supported_count\": int, "
    "\"total_count\": int, \"faithfulness_score\": float}"
)
JUDGE_USER_TEMPLATE = "QUESTION:\n{question}\n\nRETRIEVED CONTEXT:\n{context}\n\nGENERATED ANSWER:\n{answer}"

TAG_2020 = "[SUMBER: Peraturan Akademik PNC Tahun 2020]\n"
TAG_2025 = "[SUMBER: Peraturan Akademik PNC Tahun 2025]\n"
TAG_INDUK = "[SUMBER: Peraturan Induk 2025]\n"
TAG_AMEND = "[SUMBER: Amandemen Parsial 2026]\n"

IDS_5A1 = ["Q06", "Q07", "Q08", "Q09", "Q10", "Q11", "Q12", "Q13", "Q14", "Q15",
           "Q16", "Q17", "Q21", "Q23", "Q24", "Q27", "Q38", "Q39", "Q42"]
CONTROL_IDS = ["Q01", "Q02", "Q03", "Q04", "Q05"]
AMEND_QUESTIONS = [
    {"id": "A01", "type": "Mutation",
     "question": "Jika saya alpa sebanyak 18 jam dalam satu semester, apakah saya sudah dikenakan Surat Peringatan 1 (SP 1)?"},
    {"id": "A02", "type": "Deletion",
     "question": "Apakah mahasiswa yang bolos masih wajib menjalani kompensasi sebesar 3 kali lipat jumlah jam ketidakhadiran di akhir semester?"},
    {"id": "A03", "type": "Mutation",
     "question": "Saya baru menyelesaikan semester 1 dan ingin mengajukan cuti akademik, apakah sudah diperbolehkan, dan maksimal berapa semester cuti selama kuliah?"},
    {"id": "A04", "type": "Deletion",
     "question": "Apakah pemenuhan poin Satuan Pengalaman Mahasiswa (SPM) masih menjadi syarat wajib untuk mengambil ijazah?"},
    {"id": "A05", "type": "Combined",
     "question": "Bagaimana ketentuan terkini terkait batas jam alpa untuk SP 1 dan apakah masih ada sanksi kompensasi 3 kali lipat jam bolos?"},
]
IDS_5B = ["Q06", "Q07", "Q08", "Q09", "Q10", "Q11", "Q12", "Q13", "Q14", "Q15",
          "Q16", "Q17", "Q21", "Q23", "Q24", "Q27"]
S3_FATAL = ["Q06", "Q07", "Q17"]
CLAIM_DETAIL_IDS = ["Q06", "Q07", "Q17", "Q21", "Q23"]
FALSE_PASS_THRESHOLD = 0.80


# ---------------------------------------------------------------------------------------------
# Chunking (logika identik dengan Stage 3, digeneralisasi per file)
# ---------------------------------------------------------------------------------------------
def marks_for(text: str, fname: str) -> list[tuple[int, str]]:
    if fname == AMEND_FILE:  # label log-only untuk butir amandemen
        return sorted([(0, "Ketentuan Umum")] +
                      [(m.start(), f"Butir{m.group(1)}") for m in re.finditer(r"^(\d)\. ", text, re.M)])
    return s3.section_marks(text)


def chunk_file(fname: str, year: str) -> list[dict]:
    text = (CLEAN / fname).read_text(encoding="utf-8")
    marks = marks_for(text, fname)
    step = s3.CHUNK_SIZE - s3.CHUNK_OVERLAP
    out, idx, start = [], 0, 0
    while start < len(text):
        end = min(start + s3.CHUNK_SIZE, len(text))
        active = [lab for pos, lab in marks if pos <= start][-1:]
        inside = [lab for pos, lab in marks if start < pos < end]
        labels = list(dict.fromkeys(active + inside)) or ["(judul dokumen)"]
        out.append({"chunk_id": f"{fname}#{idx}", "source_file": fname, "source_year": year,
                    "chunk_index": idx, "char_start": start, "char_end": end,
                    "sections": [f"{year}:{lab}" for lab in labels], "text": text[start:end]})
        if end == len(text):
            break
        idx += 1
        start += step
    return out


class DenseIndex:
    def __init__(self, embedder, chunks: list[dict]):
        self.chunks = chunks
        self.embedder = embedder
        self.P = embedder.encode([s3.E5_PASSAGE_PREFIX + c["text"] for c in chunks],
                                 normalize_embeddings=True, batch_size=16, show_progress_bar=False)

    def search(self, question: str, k: int = s3.TOP_K) -> list[tuple[dict, float]]:
        q = self.embedder.encode([s3.E5_QUERY_PREFIX + question], normalize_embeddings=True,
                                 show_progress_bar=False)[0]
        sc = self.P @ q
        order = np.argsort(-sc)[:k]
        return [(self.chunks[int(i)], float(sc[int(i)])) for i in order]


def retrieval_log(hits) -> list[dict]:
    return [{"rank": r + 1, "chunk_id": c["chunk_id"], "source_file": c["source_file"],
             "source_year": c["source_year"], "sections": c["sections"], "dense_cosine": round(s, 6)}
            for r, (c, s) in enumerate(hits)]


# ---------------------------------------------------------------------------------------------
# LLM
# ---------------------------------------------------------------------------------------------
class Gemini:
    def __init__(self):
        from google import genai
        from google.genai import types
        key = os.environ.get("GEMINI_API_KEY")
        if not key:
            sys.exit("GEMINI_API_KEY tidak ditemukan (environment atau .env).")
        self.client, self.types, self._last = genai.Client(api_key=key), types, 0.0

    def generate(self, system: str, user: str, json_mode: bool = False) -> dict:
        kw = {"system_instruction": system, "temperature": s3.TEMPERATURE}
        if json_mode:
            kw["response_mime_type"] = "application/json"
        cfg = self.types.GenerateContentConfig(**kw)
        for attempt in range(8):
            wait = MIN_INTERVAL - (time.time() - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = time.time()
            try:
                r = self.client.models.generate_content(model=LLM_MODEL, contents=user, config=cfg)
                cand = r.candidates[0] if r.candidates else None
                um = r.usage_metadata
                return {
                    "text": r.text,
                    "finish_reason": str(cand.finish_reason) if cand else None,
                    "model_version": getattr(r, "model_version", None),
                    "usage": {"prompt_tokens": getattr(um, "prompt_token_count", None),
                              "output_tokens": getattr(um, "candidates_token_count", None),
                              "thinking_tokens": getattr(um, "thoughts_token_count", None),
                              "total_tokens": getattr(um, "total_token_count", None)} if um else None,
                    "attempts": attempt + 1,
                    "timestamp": dt.datetime.now().isoformat(timespec="seconds"),
                }
            except Exception as e:
                delay = min(120, 5 * 2 ** attempt)
                print(f"    ! {type(e).__name__}: {str(e)[:160]} -> retry dalam {delay}s", flush=True)
                time.sleep(delay)
        return {"text": None, "error": "gagal setelah 8 percobaan",
                "timestamp": dt.datetime.now().isoformat(timespec="seconds")}


class Runner:
    def __init__(self):
        self.cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
        self.llm = Gemini()

    def call(self, key: str, system: str, user: str, json_mode: bool = False) -> dict:
        key = f"{key}|{LLM_MODEL}"
        c = self.cache.get(key)
        if c and c.get("text") is not None and c.get("system") == system and c.get("prompt") == user:
            return c
        out = self.llm.generate(system, user, json_mode)
        out.update({"system": system, "prompt": user})
        self.cache[key] = out
        CACHE.write_text(json.dumps(self.cache, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"   {key.split('|')[0]}|{key.split('|')[1]}|{key.split('|')[2]}: "
              f"{(out.get('text') or out.get('error'))[:80]!r}", flush=True)
        return out


def strip(a: dict) -> dict:
    return {k: v for k, v in a.items() if k not in ("system", "prompt")}


def tok(a: dict | None) -> int:
    return ((a or {}).get("usage") or {}).get("total_tokens") or 0


# ---------------------------------------------------------------------------------------------
def main():
    bench = {q["id"]: q for q in json.loads(s3.BENCH.read_text(encoding="utf-8"))}
    from sentence_transformers import SentenceTransformer
    embedder = SentenceTransformer(s3.EMBED_MODEL, device="cpu")
    ch20, ch25 = chunk_file("clean_2020.md", "2020"), chunk_file("clean_2025.md", "2025")
    chA = chunk_file(AMEND_FILE, "2026")
    print(f"Chunk: 2020={len(ch20)} 2025={len(ch25)} amandemen={len(chA)}", flush=True)
    idx_combined = DenseIndex(embedder, ch20 + ch25)
    idx_amend = DenseIndex(embedder, chA)
    idx_partial = DenseIndex(embedder, ch25 + chA)
    run = Runner()

    # -------------------------------- 5A-1 --------------------------------
    print("== Modul 5A-1 ==", flush=True)
    res_5a1 = []
    for qid in IDS_5A1:
        q = bench[qid]
        hits = idx_combined.search(q["question"])
        ctx = s3.CONTEXT_SEPARATOR.join((TAG_2020 if c["source_year"] == "2020" else TAG_2025) + c["text"]
                                        for c, _ in hits)
        user = s3.USER_TEMPLATE.format(context=ctx, question=q["question"])
        a = run.call(f"5A1|{qid}|version_aware_tagging", VERSION_AWARE_PROMPT, user)
        res_5a1.append({"id": qid, "cluster": q["cluster"], "cluster_name": q["cluster_name"],
                        "question": q["question"], "gold_clauses": q["gold_clauses"],
                        "retrieved_chunks": retrieval_log(hits), "context_sent": ctx,
                        "answer": strip(a)})

    # -------------------------------- 5A-2 --------------------------------
    print("== Modul 5A-2 ==", flush=True)
    qs_5a2 = [{"id": i, "group": "kontrol", "type": "Kontrol (pasal 2025 tidak diubah)",
               "question": bench[i]["question"], "gold_clauses": bench[i]["gold_clauses"]} for i in CONTROL_IDS]
    qs_5a2 += [{"id": a["id"], "group": "target_amandemen", "type": a["type"], "question": a["question"],
                "gold_clauses": None} for a in AMEND_QUESTIONS]
    res_5a2 = []
    for q in qs_5a2:
        entry = {**q, "conditions": {}}
        # filter_latest_only
        hits = idx_amend.search(q["question"])
        ctx = s3.CONTEXT_SEPARATOR.join(c["text"] for c, _ in hits)
        a = run.call(f"5A2|{q['id']}|filter_latest_only", NEUTRAL_PROMPT,
                     s3.USER_TEMPLATE.format(context=ctx, question=q["question"]))
        entry["conditions"]["filter_latest_only"] = {"retrieved_chunks": retrieval_log(hits),
                                                     "context_sent": ctx, "answer": strip(a)}
        # version_aware_partial
        hits = idx_partial.search(q["question"])
        ctx = s3.CONTEXT_SEPARATOR.join((TAG_AMEND if c["source_file"] == AMEND_FILE else TAG_INDUK) + c["text"]
                                        for c, _ in hits)
        a = run.call(f"5A2|{q['id']}|version_aware_partial", AMENDMENT_AWARE_PROMPT,
                     s3.USER_TEMPLATE.format(context=ctx, question=q["question"]))
        entry["conditions"]["version_aware_partial"] = {"retrieved_chunks": retrieval_log(hits),
                                                        "context_sent": ctx, "answer": strip(a)}
        res_5a2.append(entry)

    # -------------------------------- 5B --------------------------------
    print("== Modul 5B ==", flush=True)
    s3raw = json.loads((OUT / "stage3_raw_results.json").read_text(encoding="utf-8"))
    s3res = {r["id"]: r for r in s3raw["results"]}
    res_5b = []
    for qid in IDS_5B:
        r = s3res[qid]
        for cond in ["vanilla_rag", "hybrid_rag"]:
            ans_text = r["answers"][cond]["text"]
            user = JUDGE_USER_TEMPLATE.format(question=r["question"], context=r["context_sent"][cond],
                                              answer=ans_text)
            a = run.call(f"5B|{qid}|{cond}", JUDGE_PROMPT, user, json_mode=True)
            parsed, perr = None, None
            try:
                parsed = json.loads(a["text"])
            except Exception as e:  # catat apa adanya, tanpa perbaikan manual
                perr = f"{type(e).__name__}: {e}"
            claims = (parsed or {}).get("claims") or []
            sup = sum(1 for c in claims if c.get("supported") is True)
            tot = len(claims)
            res_5b.append({
                "id": qid, "cluster": r["cluster"], "condition": cond, "question": r["question"],
                "generated_answer": ans_text,
                "judge_raw": strip(a), "judge_parse_error": perr,
                "claims": claims,
                "judge_reported": {k: (parsed or {}).get(k) for k in
                                   ("supported_count", "total_count", "faithfulness_score")},
                "total_claims": tot, "supported_claims": sup,
                "faithfulness_score": round(sup / tot, 4) if tot else None,
                "false_pass": (sup / tot >= FALSE_PASS_THRESHOLD) if tot else None,
            })

    # -------------------------------- ringkasan --------------------------------
    scores = [x["faithfulness_score"] for x in res_5b if x["faithfulness_score"] is not None]

    def stats(rows):
        sc = [x["faithfulness_score"] for x in rows if x["faithfulness_score"] is not None]
        fp = sum(1 for x in rows if x["false_pass"])
        return {"n": len(rows), "n_scored": len(sc), "mean_faithfulness": round(float(np.mean(sc)), 4) if sc else None,
                "n_score_ge_0_80": fp, "false_pass_rate": round(fp / len(rows), 4) if rows else None}

    summary_5b = {
        "all": stats(res_5b),
        "by_condition": {c: stats([x for x in res_5b if x["condition"] == c]) for c in ["vanilla_rag", "hybrid_rag"]},
        "by_cluster": {k: stats([x for x in res_5b if x["cluster"] == k]) for k in ["K1", "K2"]},
        "s3_fatal": {"ids": S3_FATAL, **stats([x for x in res_5b if x["id"] in S3_FATAL]),
                     "detail": [{"id": x["id"], "condition": x["condition"], "total_claims": x["total_claims"],
                                 "supported_claims": x["supported_claims"],
                                 "faithfulness_score": x["faithfulness_score"], "false_pass": x["false_pass"]}
                                for x in res_5b if x["id"] in S3_FATAL]},
        "judge_mismatch_with_python": sum(1 for x in res_5b if x["judge_reported"]["supported_count"] is not None and
                                          (x["judge_reported"]["supported_count"] != x["supported_claims"] or
                                           x["judge_reported"]["total_count"] != x["total_claims"])),
        "parse_errors": sum(1 for x in res_5b if x["judge_parse_error"]),
    }
    tokens = {
        "5A-1": sum(tok(x["answer"]) for x in res_5a1),
        "5A-2": sum(tok(c["answer"]) for x in res_5a2 for c in x["conditions"].values()),
        "5B": sum(tok(x["judge_raw"]) for x in res_5b),
    }
    tokens["total"] = sum(tokens.values())
    all_answers = ([x["answer"] for x in res_5a1] + [c["answer"] for x in res_5a2 for c in x["conditions"].values()]
                   + [x["judge_raw"] for x in res_5b])
    import sentence_transformers, torch, google.genai
    meta = {
        "run_timestamp": dt.datetime.now().isoformat(timespec="seconds"),
        "llm_provider": "Google Gemini API (google-genai SDK)",
        "llm_model_requested": LLM_MODEL,
        "llm_model_version_returned": sorted({a.get("model_version") for a in all_answers if a.get("model_version")}),
        "llm_temperature": s3.TEMPERATURE,
        "llm_other_params": "default (top_p, thinking tidak diatur); 5B: response_mime_type=application/json",
        "embedding_model": s3.EMBED_MODEL,
        "embedding_input_format": {"query_prefix": s3.E5_QUERY_PREFIX, "passage_prefix": s3.E5_PASSAGE_PREFIX,
                                   "normalize_embeddings": True, "similarity": "cosine"},
        "chunking": {"chunk_size_chars": s3.CHUNK_SIZE, "overlap_chars": s3.CHUNK_OVERLAP,
                     "per_file": True, "n_chunks": {"clean_2020.md": len(ch20), "clean_2025.md": len(ch25),
                                                     AMEND_FILE: len(chA)}},
        "retrieval": f"dense cosine top_k={s3.TOP_K} (tanpa BM25/reranker/query rewriting)",
        "source_tags": "ditambahkan ke awal teks chunk SETELAH retrieval, hanya pada konteks yang dikirim ke LLM; "
                       "embedding chunk tidak memuat tag (identik dengan Stage 3)",
        "context_separator": s3.CONTEXT_SEPARATOR,
        "user_prompt_template": s3.USER_TEMPLATE,
        "system_prompts": {"neutral_stage3": NEUTRAL_PROMPT, "version_aware_5A1": VERSION_AWARE_PROMPT,
                           "amendment_aware_5A2": AMENDMENT_AWARE_PROMPT, "judge_5B": JUDGE_PROMPT},
        "judge_user_template": JUDGE_USER_TEMPLATE,
        "notes": [
            f"Indeks filter_latest_only hanya berisi {len(chA)} chunk ({AMEND_FILE}); top_k=5 karenanya "
            f"mengembalikan {min(len(chA), s3.TOP_K)} chunk.",
            "5B membaca context_sent & answers dari outputs/stage3_raw_results.json; faithfulness_score dihitung "
            "ulang di Python = supported_claims / total_claims dari daftar claims judge.",
        ],
        "versions": {"python": platform.python_version(), "sentence_transformers": sentence_transformers.__version__,
                     "torch": torch.__version__, "google_genai": getattr(google.genai, "__version__", "n/a")},
    }
    raw = {"metadata": meta, "token_usage": tokens, "summary_5B": summary_5b,
           "chunks": {"combined_2020_2025": [c["chunk_id"] for c in ch20 + ch25],
                      "amendment": chA},
           "module_5A1": res_5a1, "module_5A2": res_5a2, "module_5B": res_5b}
    (OUT / "stage5_results.json").write_text(json.dumps(raw, ensure_ascii=False, indent=1), encoding="utf-8")
    write_review(raw, OUT / "stage5_review_sheet.md")

    n_err = sum(1 for a in all_answers if a.get("text") is None)
    finishes = sorted({str(a.get("finish_reason")) for a in all_answers})
    print("\n==== RINGKASAN ====")
    print(f"Panggilan LLM: 5A-1={len(res_5a1)}  5A-2={sum(len(x['conditions']) for x in res_5a2)}  5B={len(res_5b)}  "
          f"gagal={n_err}  finish={finishes}")
    print(f"Token: {tokens}")
    print(f"5B: {json.dumps({k: summary_5b[k] for k in ('all', 'by_condition')}, ensure_ascii=False)}")
    print(f"5B S3 Fatal: {json.dumps({k: v for k, v in summary_5b['s3_fatal'].items() if k != 'detail'})}")
    print(f"5B parse_errors={summary_5b['parse_errors']} judge_mismatch={summary_5b['judge_mismatch_with_python']}")


# ---------------------------------------------------------------------------------------------
def top5(ret: list[dict]) -> str:
    return "  \n".join(f"#{r['rank']} {r['source_year']} [{', '.join(s.split(':')[1] for s in r['sections'])}] "
                       f"(cos {r['dense_cosine']:.4f})" for r in ret)


def ans(a: dict) -> str:
    return (a.get("text") or f"ERROR: {a.get('error')}").strip()


def write_review(raw: dict, path: Path) -> None:
    m, t, s = raw["metadata"], raw["token_usage"], raw["summary_5B"]
    L = ["# Tahap 5 — Review Sheet (Stress-Test Engineering & Audit Faithfulness)", "",
         "## 1. Ringkasan Eksekusi", "",
         f"- Waktu eksekusi: {m['run_timestamp']}",
         f"- LLM: `{m['llm_model_requested']}` (versi dilaporkan API: {', '.join(m['llm_model_version_returned'])}) "
         f"· temperature={m['llm_temperature']}",
         f"- Embedding: `{m['embedding_model']}` · chunking {m['chunking']['chunk_size_chars']}/"
         f"{m['chunking']['overlap_chars']} · {m['retrieval']}",
         f"- Jumlah chunk: {m['chunking']['n_chunks']}",
         f"- Tag sumber: {m['source_tags']}",
         *[f"- Catatan: {n}" for n in m["notes"]], "",
         "| Modul | Panggilan LLM | Total token |", "|---|---:|---:|",
         f"| 5A-1 Version-aware tagging | {len(raw['module_5A1'])} | {t['5A-1']:,} |",
         f"| 5A-2 Simulasi amandemen parsial | {sum(len(x['conditions']) for x in raw['module_5A2'])} | {t['5A-2']:,} |",
         f"| 5B Audit Faithfulness (judge) | {len(raw['module_5B'])} | {t['5B']:,} |",
         f"| **Total** | **{len(raw['module_5A1']) + 20 + len(raw['module_5B'])}** | **{t['total']:,}** |", "",
         "Lembar ini memuat keluaran mentah. Skor 5B adalah keluaran LLM-as-a-Judge (dihitung ulang di Python), "
         "bukan penilaian peneliti.", "",
         "## 2. Modul 5A-1 — Version-Aware Tagging + Prompt (19 soal)", ""]
    for r in raw["module_5A1"]:
        L += ["---", "", f"### {r['id']} · {r['cluster']} — {r['cluster_name']}", "",
              f"**Pertanyaan:** {r['question']}", "", f"**Gold clauses:** {', '.join(r['gold_clauses'])}", "",
              "**Top-5 (source_year [bagian]):**  ", top5(r["retrieved_chunks"]), "",
              "**Jawaban:**", "", ans(r["answer"]), ""]
    L += ["## 3. Modul 5A-2 — Simulasi Amandemen Parsial (10 soal × 2 kondisi)", "",
          "- `filter_latest_only`: indeks hanya `amendment_2026_sim.md`, system prompt netral Stage 3.",
          "- `version_aware_partial`: indeks `clean_2025.md` + `amendment_2026_sim.md` dengan tag sumber, "
          "system prompt sadar amandemen.", ""]
    for r in raw["module_5A2"]:
        f, v = r["conditions"]["filter_latest_only"], r["conditions"]["version_aware_partial"]
        L += ["---", "", f"### {r['id']} · {r['type']}", "", f"**Pertanyaan:** {r['question']}", ""]
        if r["gold_clauses"]:
            L += [f"**Gold clauses (Stage 3):** {', '.join(r['gold_clauses'])}", ""]
        L += ["| | filter_latest_only | version_aware_partial |", "|---|---|---|",
              f"| Top-5 | {top5(f['retrieved_chunks']).replace(chr(10), ' ')} | "
              f"{top5(v['retrieved_chunks']).replace(chr(10), ' ')} |", "",
              "**Jawaban `filter_latest_only`:**", "", ans(f["answer"]), "",
              "**Jawaban `version_aware_partial`:**", "", ans(v["answer"]), ""]
    L += ["## 4. Modul 5B — Audit Blind-Spot Faithfulness ala RAGAS (32 evaluasi)", "",
          "Judge reference-free: hanya menerima question, retrieved_context (context_sent Stage 3), dan "
          "generated_answer. Skor = klaim didukung / total klaim (dihitung di Python).", "",
          "| ID | Klaster | Kondisi | Total Klaim | Klaim Didukung | Faithfulness | False Pass (≥ 0.80) |",
          "|---|---|---|---:|---:|---:|---|"]
    for x in raw["module_5B"]:
        sc = "-" if x["faithfulness_score"] is None else f"{x['faithfulness_score']:.4f}"
        fp = "-" if x["false_pass"] is None else ("YA" if x["false_pass"] else "tidak")
        L.append(f"| {x['id']} | {x['cluster']} | {x['condition']} | {x['total_claims']} | "
                 f"{x['supported_claims']} | {sc} | {fp} |")
    a = s["all"]
    L += ["", "### Statistik", "",
          "| Subset | n | Rata-rata Faithfulness | Skor ≥ 0.80 | False Pass Rate |", "|---|---:|---:|---:|---:|"]
    rows = [("Semua", a)] + [(f"Kondisi {k}", v) for k, v in s["by_condition"].items()] + \
           [(f"Klaster {k}", v) for k, v in s["by_cluster"].items()] + [("S3 Fatal (Q06, Q07, Q17)", s["s3_fatal"])]
    for name, st in rows:
        L.append(f"| {name} | {st['n']} | {st['mean_faithfulness']} | {st['n_score_ge_0_80']} | {st['false_pass_rate']} |")
    L += ["", f"- Error parsing JSON judge: {s['parse_errors']} · selisih hitungan judge vs Python: "
              f"{s['judge_mismatch_with_python']} sampel", "",
          "### Rincian klaim yang dinilai supported (Q06, Q07, Q17, Q21, Q23)", ""]
    for x in raw["module_5B"]:
        if x["id"] not in CLAIM_DETAIL_IDS:
            continue
        L += [f"#### {x['id']} · {x['condition']} — skor {x['faithfulness_score']} "
              f"({x['supported_claims']}/{x['total_claims']})", ""]
        sup = [c for c in x["claims"] if c.get("supported") is True]
        L += [f"- ✔ {c.get('claim')}  \n  _alasan judge:_ {c.get('reason')}" for c in sup] or ["- (tidak ada)"]
        uns = [c for c in x["claims"] if c.get("supported") is not True]
        if uns:
            L += [f"- ✘ {c.get('claim')}  \n  _alasan judge:_ {c.get('reason')}" for c in uns]
        L.append("")
    path.write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    main()
