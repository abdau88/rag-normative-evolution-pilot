"""
Tahap 1 - Audit Korpus (pilot study RAG).

Membaca PDF di data/raw/ (READ-ONLY, tidak dimodifikasi), lalu:
  1. Format file, jumlah halaman, deteksi halaman native-text vs scan/gambar.
  2. Menyimpan ekstraksi teks mentah (vanilla PyMuPDF, tanpa perbaikan) ke
     data/extracted/raw_<tahun>.txt  (antar halaman dipisah karakter form-feed \\f).
  3. Deteksi header/footer berulang, nomor halaman, dan halaman bertabel.
  4. Mengambil sampel teks mentah dari halaman bertabel.
  5. Memetakan struktur BAB / Pasal dan kalimat rujukan silang.
Ringkasan mesin disimpan ke outputs/stage1_audit_summary.json.

Pemakaian:  python scripts/stage1_audit.py
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

import pymupdf as fitz  # PyMuPDF

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
EXT_DIR = ROOT / "data" / "extracted"
OUT_DIR = ROOT / "outputs"

DOCS = {"2020": RAW_DIR / "perak2020.pdf", "2025": RAW_DIR / "perak2025.pdf"}

LOW_CHAR_THRESHOLD = 100        # halaman < 100 karakter dianggap "sangat sedikit"
HF_LINES = 3                    # jumlah baris atas/bawah yang diperiksa utk header/footer
HF_MIN_RATIO = 0.3              # baris harus muncul di >= 30% halaman agar dianggap berulang
TABLE_KEYWORDS = ["sks", "nilai", "sanksi", "bobot", "huruf", "angka", "ipk", "predikat", "semester"]

PAGE_NUM_PATTERNS = [
    re.compile(r"^\s*-?\s*\d{1,3}\s*-?\s*$"),                       # "12", "- 12 -"
    re.compile(r"^\s*(halaman|hal\.?|page)\s*\d{1,3}(\s*(dari|of)\s*\d+)?\s*$", re.I),
    re.compile(r"^\s*\d{1,3}\s*/\s*\d{1,3}\s*$"),                   # "3/40"  (gaya 2020)
    re.compile(r"^\s*\d{1,3}\s*\|"),                                 # "3 | Peraturan ..." (gaya 2025)
]
# Baris yang sering muncul di tepi halaman tetapi merupakan struktur isi, bukan header/footer.
STRUCTURAL_EDGE = re.compile(r"^(pasal #|bab [ivxlc]+|#\.?|[a-z]\.?)$")

BAB_RE = re.compile(r"^\s*BAB\s+([IVXLC]+)\b\.?\s*(.*)$", re.M)
BAGIAN_RE = re.compile(r"^\s*BAGIAN\s+(KESATU|KEDUA|KETIGA|KEEMPAT|KELIMA)\b\.?\s*:?\s*(.*)$", re.M)
PASAL_RE = re.compile(r"^\s*Pasal\s+(\d+[A-Z]?)\s*$", re.M)          # judul pasal di badan teks
TOC_PASAL_RE = re.compile(r"^\s*Pasal\s+(\d+)[.\s]+\S", re.M)       # entri pasal di Daftar Isi
# Rujukan silang: dicari pada teks yang spasinya sudah dirapatkan (kalimat bisa terpotong baris).
XREF_RE = re.compile(
    r"[^.;:]{0,220}?(?:sebagaimana\s+(?:dimaksud|dimaksudkan|dijelaskan|disebutkan|diatur)\s+(?:pada|dalam)|"
    r"seperti\s+(?:yang\s+)?(?:tersebut|tercantum|dimaksudkan)\s+(?:pada|dalam)|"
    r"mengacu\s+(?:pada|kepada)|merujuk\s+(?:pada|kepada)|berdasarkan\s+pasal|"
    r"diatur\s+dalam\s+(?:bagian|pedoman|buku|peraturan)|"
    r"pelanggaran\s+terhadap\s+(?:pasal|ketentuan))[^.;]{0,220}[.;]",
    re.I,
)


def norm_line(s: str) -> str:
    """Normalisasi baris utk deteksi header/footer: angka -> #, spasi dirapatkan."""
    return re.sub(r"\s+", " ", re.sub(r"\d+", "#", s)).strip().lower()


def is_page_number(s: str) -> bool:
    return any(p.match(s) for p in PAGE_NUM_PATTERNS)


def audit(year: str, path: Path) -> dict:
    doc = fitz.open(path)
    pages = []
    texts = []
    top_counter, bottom_counter = Counter(), Counter()
    page_number_hits = []

    for i, page in enumerate(doc, start=1):
        text = page.get_text("text")
        texts.append(text)
        n_chars = len(text.strip())
        n_images = len(page.get_images(full=True))
        lines = [l for l in text.splitlines() if l.strip()]

        for l in set(norm_line(x) for x in lines[:HF_LINES]):
            top_counter[l] += 1
        for l in set(norm_line(x) for x in lines[-HF_LINES:]):
            bottom_counter[l] += 1

        edge = lines[:HF_LINES] + lines[-HF_LINES:]
        pn = [l.strip() for l in edge if is_page_number(l)]
        if pn:
            page_number_hits.append({"page": i, "found": pn})

        try:
            tabs = page.find_tables()
            tables = [
                {"bbox": [round(v, 1) for v in t.bbox], "rows": t.row_count, "cols": t.col_count}
                for t in tabs.tables
            ]
        except Exception as e:  # find_tables bisa gagal pada halaman tertentu
            tables = [{"error": str(e)}]

        pages.append({
            "page": i,
            "chars": n_chars,
            "images": n_images,
            "low_text": n_chars < LOW_CHAR_THRESHOLD,
            "likely_scanned": n_chars < LOW_CHAR_THRESHOLD and n_images > 0,
            "tables": tables,
        })

    n = len(doc)
    min_hits = max(2, int(n * HF_MIN_RATIO))
    def split_hf(counter):
        real, structural = [], []
        for l, c in counter.most_common():
            if c < min_hits or not l:
                continue
            (structural if STRUCTURAL_EDGE.match(l) else real).append((l, c))
        return real, structural
    headers, headers_fp = split_hf(top_counter)
    footers, footers_fp = split_hf(bottom_counter)

    # Simpan teks mentah apa adanya; halaman dipisah form-feed.
    EXT_DIR.mkdir(parents=True, exist_ok=True)
    full = "\f".join(texts)
    (EXT_DIR / f"raw_{year}.txt").write_text(full, encoding="utf-8")

    # Sampel teks mentah halaman bertabel (prioritas yang memuat kata kunci).
    table_pages = [p for p in pages if p["tables"] and "error" not in p["tables"][0]]
    def kw_score(p):
        t = texts[p["page"] - 1].lower()
        return sum(t.count(k) for k in TABLE_KEYWORDS)
    samples = []
    for p in sorted(table_pages, key=kw_score, reverse=True)[:2]:
        samples.append({"page": p["page"], "tables": p["tables"], "raw_text": texts[p["page"] - 1][:1800]})

    # Struktur BAB/Pasal - abaikan halaman Daftar Isi agar entri TOC tidak terhitung sbg BAB.
    page_starts, pos = [], 0
    for t in texts:
        page_starts.append(pos)
        pos += len(t) + 1
    # Halaman Daftar Isi: banyak entri "Pasal N Judul" satu baris, tanpa judul pasal berdiri sendiri.
    toc_pages = {i for i, t in enumerate(texts)
                 if len(TOC_PASAL_RE.findall(t)) >= 2 and not PASAL_RE.search(t)}
    def page_of(off):
        return max(i for i, s in enumerate(page_starts) if s <= off)
    def in_toc(off):
        return page_of(off) in toc_pages
    toc_text = "\n".join(texts[i] for i in sorted(toc_pages))
    toc_pasal = sorted({int(x) for x in TOC_PASAL_RE.findall(toc_text)})
    bagians = [{"bagian": m.group(1), "title": m.group(2).strip(), "page": page_of(m.start()) + 1}
               for m in BAGIAN_RE.finditer(full) if not in_toc(m.start())]
    babs = [{"bab": m.group(1), "title_same_line": m.group(2).strip(), "offset": m.start()}
            for m in BAB_RE.finditer(full) if not in_toc(m.start())]
    # judul BAB biasanya di baris berikutnya
    for b in babs:
        after = full[b["offset"]:b["offset"] + 300].splitlines()
        rest = [l.strip() for l in after[1:4] if l.strip()]
        b["title"] = b["title_same_line"] or (rest[0] if rest else "")
    pasals = []
    for m in PASAL_RE.finditer(full):
        nxt = [l.strip() for l in full[m.end():m.end() + 200].splitlines() if l.strip()]
        pasals.append({"pasal": m.group(1), "offset": m.start(), "page": page_of(m.start()) + 1,
                       "title": re.sub(r"\s+", " ", nxt[0]) if nxt else ""})
    for b_idx, b in enumerate(babs):
        end = babs[b_idx + 1]["offset"] if b_idx + 1 < len(babs) else len(full)
        ps = [p["pasal"] for p in pasals if b["offset"] <= p["offset"] < end]
        b["pasal_range"] = f"{ps[0]}–{ps[-1]}" if ps else "-"
        b["n_pasal"] = len(ps)

    body_pasal = {int(p["pasal"]) for p in pasals if p["pasal"].isdigit()}
    missing_in_text = [n for n in toc_pasal if n not in body_pasal]

    flat = re.sub(r"\s+", " ", full)
    xrefs = [m.group(0).strip(" .;") for m in XREF_RE.finditer(flat)]

    # Metrik noise ekstraksi vanilla
    all_lines = [l for l in full.splitlines() if l.strip()]
    noise = {
        "nonempty_lines": len(all_lines),
        "single_word_lines": sum(1 for l in all_lines if len(l.split()) == 1
                                 and not re.fullmatch(r"\s*(\d+|[a-z])\.\s*", l)),
        "orphan_list_marker_lines": sum(1 for l in all_lines if re.fullmatch(r"\s*(\d+|[a-z])\.\s*", l)),
        "whitespace_only_lines": sum(1 for l in full.splitlines() if l and not l.strip()),
        "private_use_glyphs": sum(1 for ch in full if 0xE000 <= ord(ch) <= 0xF8FF),
        "math_alnum_chars": sum(1 for ch in full if 0x1D400 <= ord(ch) <= 0x1D7FF),
        "letter_spaced_header_example": next((l.strip() for l in all_lines
                                              if re.search(r"(?:\b\w ){6,}", l)), None),
    }

    meta = doc.metadata
    return {
        "year": year,
        "file": path.name,
        "format": f"PDF (fitz: {doc.metadata.get('format', '')})",
        "size_bytes": path.stat().st_size,
        "producer": meta.get("producer"),
        "creator": meta.get("creator"),
        "n_pages": n,
        "total_chars": sum(p["chars"] for p in pages),
        "low_text_pages": [p["page"] for p in pages if p["low_text"]],
        "likely_scanned_pages": [p["page"] for p in pages if p["likely_scanned"]],
        "pages_with_images": [p["page"] for p in pages if p["images"]],
        "char_stats": {
            "min": min(p["chars"] for p in pages),
            "max": max(p["chars"] for p in pages),
            "mean": round(sum(p["chars"] for p in pages) / n, 1),
        },
        "repeated_headers": headers[:10],
        "repeated_footers": footers[:10],
        "edge_lines_structural_false_positive": (headers_fp + footers_fp)[:10],
        "toc_pages": sorted(i + 1 for i in toc_pages),
        "page_number_pages": len(page_number_hits),
        "page_number_examples": page_number_hits[:5],
        "table_pages": [p["page"] for p in table_pages],
        "n_table_pages": len(table_pages),
        "table_samples": samples,
        "babs": [{k: v for k, v in b.items() if k not in ("offset", "title_same_line")} for b in babs],
        "bagians": bagians,
        "n_pasal_total": len(pasals),
        "pasal_list": [{"pasal": p["pasal"], "title": p["title"], "page": p["page"]} for p in pasals],
        "toc_pasal_count": len(toc_pasal),
        "pasal_in_toc_but_missing_in_text_layer": missing_in_text,
        "xref_count": len(xrefs),
        "xref_examples": xrefs[:25],
        "extraction_noise": noise,
        "pages": pages,
    }


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    results = {y: audit(y, p) for y, p in DOCS.items()}
    (OUT_DIR / "stage1_audit_summary.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    for y, r in results.items():
        print(f"== {y}: {r['file']} | {r['n_pages']} hlm | chars={r['total_chars']} "
              f"| low-text={r['low_text_pages']} | scanned?={r['likely_scanned_pages']}")
        print(f"   headers={r['repeated_headers'][:4]}")
        print(f"   footers={r['repeated_footers'][:4]}")
        print(f"   page-number pages={r['page_number_pages']} | table pages ({r['n_table_pages']})={r['table_pages']}")
        print(f"   BAB={len(r['babs'])} | Pasal={r['n_pasal_total']} (TOC={r['toc_pasal_count']}, "
              f"hilang dari teks={r['pasal_in_toc_but_missing_in_text_layer']}) | xref={r['xref_count']}")


if __name__ == "__main__":
    main()
