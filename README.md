# Pola Kegagalan RAG pada Dokumen Normatif yang Berevolusi: Pilot Study Peraturan Akademik PNC 2020–2025

Panduan teknis ringkas mengenai alur pengujian diagnostik, pelokalan kesalahan, uji ketahanan rekayasa, dan audit metrik evaluasi sistem Retrieval-Augmented Generation (RAG) pada dokumen peraturan yang berubah versi.

| Atribut | Keterangan Teknis |
|---|---|
| Fokus Eksperimen | Pengujian teknis terkontrol untuk memetakan pola kegagalan sistem RAG saat membaca dokumen normatif lintas versi (studi awal disertasi bidang SE4AI). |
| Data Uji (Korpus) | Peraturan Akademik Politeknik Negeri Cilacap versi 2020 dan 2025, ditambah 1 dokumen simulasi amandemen parsial tahun 2026. |
| Model & Konfigurasi | Embedding `intfloat/multilingual-e5-small`; LLM `gemini-3.5-flash-lite` (temperature = 0.0); pemotongan teks 1.800 karakter (overlap 300 karakter). |
| Versi & Status | Versi 4 (Revisi Ringkas & Teknis) — Seluruh alur Tahap 1 sampai Tahap 5 telah selesai dieksekusi. |

## 1. Gambaran Umum dan Alur Kerja Pipeline

Sistem Retrieval-Augmented Generation (RAG) bekerja dengan cara mencari potongan teks yang relevan dari kumpulan dokumen (retrieval), lalu menyerahkannya kepada model bahasa (LLM) untuk dirangkum menjadi jawaban (generation). Eksperimen ini tidak bertujuan membuat aplikasi chatbot, melainkan menguji bagaimana sistem RAG bereaksi ketika dokumen peraturan mengalami pembaruan versi—misalnya ada pasal yang dihapus, angkanya berubah, atau mengandung kekeliruan internal.

Agar pembaca mudah mengikuti prosesnya dari awal sampai akhir, eksperimen dibagi menjadi lima tahap berurutan yang dapat dijalankan ulang secara lokal. Setiap tahap memisahkan skrip eksekusi dari kunci jawaban evaluasi agar tidak terjadi kebocoran data (data leakage).

```mermaid
flowchart TD
    RAW[("📄 <b>data/raw/</b><br/>PDF asli<br/>perak2020.pdf + perak2025.pdf")]

    subgraph T1["TAHAP 1 · Audit Teknis — scripts/stage1_audit.py"]
        A1["Audit teknis PDF<br/>pisahkan cacat file (noise) vs perubahan aturan asli"]
    end

    subgraph T2["TAHAP 2 · Korpus & Benchmark — scripts/stage2_prepare_corpus.py"]
        A2A["<b>2A</b> · Bersihkan teks ke Markdown<br/>(0 token hilang)"]
        A2B["<b>2B</b> · Susun 45 soal uji<br/>5 klaster K0–K4"]
        C1[("clean_2020.md<br/>clean_2025.md")]
        C2[("benchmarks/<br/>questions_45.json")]
        A2A --> C1
        A2B --> C2
    end

    subgraph T3["TAHAP 3 · Eksperimen — scripts/stage3_run_experiment.py"]
        IDX["Indeks gabungan 64 chunk<br/>(1.800 karakter, overlap 300)"]
        V["(1) Vanilla RAG<br/>dense cosine"]
        H["(2) Hybrid RAG<br/>BM25 + dense, RRF"]
        O["(3) Oracle Context<br/>pasal 2025 yang benar"]
        IDX --> V & H
    end

    subgraph T4["TAHAP 4 · Evaluasi Blind & Analisis Error"]
        E4["Nilai akurasi 135 inferensi<br/>9 kode error · keparahan S1–S3"]
    end

    subgraph T5["TAHAP 5 · Stress-Test & Audit Metrik — scripts/stage5_stress_test.py"]
        M1["<b>5A-1</b><br/>Label versi + prompt"]
        M2["<b>5A-2</b><br/>Amandemen parsial 2026"]
        M3["<b>5B</b><br/>Audit Faithfulness"]
    end

    RAW --> A1
    A1 --> A2A & A2B
    C1 --> IDX
    C1 --> O
    C2 --> V & H & O
    V & H & O --> E4
    E4 --> M1 & M2 & M3

    classDef data fill:#eef2f7,stroke:#64748b,color:#0f172a;
    classDef step fill:#ffffff,stroke:#94a3b8,color:#0f172a;
    classDef cond fill:#f8fafc,stroke:#475569,color:#0f172a;
    class RAW,C1,C2 data;
    class A1,A2A,A2B,IDX,E4 step;
    class V,H,O,M1,M2,M3 cond;
```

### Struktur Direktori Repositori

```
project-root/
├── data/
│   ├── raw/         # PDF asli tanpa diubah (perak2020.pdf, perak2025.pdf)
│   ├── extracted/   # Hasil ekstraksi teks mentah sebelum dibersihkan
│   └── clean/       # Teks bersih siap uji (clean_2020.md, clean_2025.md, amendment_2026_sim.md)
├── scripts/         # Skrip Python per tahap (stage1_audit.py s.d. stage5_stress_test.py)
├── benchmarks/      # Bank 45 soal uji tanpa kunci jawaban (questions_45.json)
└── outputs/         # Log audit, hasil mentah JSON, dan lembar evaluasi manual (review sheet)
```

## 2. Tahap 1 — Audit Teknis Dokumen Sumber

Langkah pertama adalah memeriksa kondisi teknis berkas PDF asli menggunakan pustaka PyMuPDF 1.28.2 melalui `scripts/stage1_audit.py`. Tujuannya sederhana: memastikan kegagalan sistem RAG nantinya benar-benar disebabkan oleh algoritma, bukan karena file PDF yang rusak saat dibaca komputer.

| Karakteristik Teknis | Peraturan Akademik 2020 | Peraturan Akademik 2025 |
|---|---|---|
| Ukuran & Halaman | 1,65 MB — 43 halaman (38 teks + 5 gambar scan) | 1,11 MB — 33 halaman (29 teks + 4 gambar scan) |
| Struktur Pasal | 4 Bagian, 8 BAB, 57 Pasal | 4 Bagian, 9 BAB, 46 Pasal |
| Halaman Scan Penting | SK Direktur No. 334/PL.43/HK.02/2020 | SK Direktur No. 206/PL43/HK.03.01/2025 & Pasal 46 |
| Tabel & Rujukan Silang | 5 tabel; 11 kalimat rujukan silang | 3 tabel (ada sel gabungan); 34 kalimat rujukan silang |

Dari hasil audit, temuan dipisahkan secara tegas menjadi dua kelompok:

- **Gangguan Teknis (Engineering Noise — dibersihkan di Tahap 2):** halaman gambar scan yang belum terbaca sebagai teks (SK Direktur dan Pasal 46), tabel dengan kolom tergabung yang berantakan saat diekstrak, header/footer berulang, 77 simbol Wingdings, dan penomoran daftar yang terputus.
- **Perubahan & Cacat Asli Dokumen (dipertahankan sebagai target uji):** (1) aturan 2020 yang dihapus total di 2025 tanpa pengganti (seperti status Lulus Percobaan, BAB Beasiswa, aturan DO 3 hari, masa berlaku SP, jenjang D1/D2, dan nilai T); (2) perubahan penomoran pasal (57 menjadi 46 pasal), perubahan batas angka (misalnya batas SP 1 naik dari 10 jam menjadi 16 jam), serta pencabutan aturan lama secara umum tanpa menyebut nomor SK 2020; dan (3) cacat bawaan dokumen asli seperti rujukan ayat yang salah alamat (Ps 20 ayat 9), salah ketik angka (3,01 sd.,50 pada Ps 30 ayat 12), serta rujukan ke dokumen luar yang tidak ada di korpus (skor TOEFL, poin SPM).

## 3. Tahap 2 — Pembersihan Korpus dan Penyusunan Soal Uji

### 3.1 Pembersihan Teks Terkontrol (Tahap 2A)

Skrip `scripts/stage2_prepare_corpus.py` mengonversi kedua PDF menjadi berkas Markdown bersih: `clean_2020.md` (6.120 kata, 57 pasal) dan `clean_2025.md` (6.841 kata, 46 pasal). Validasi otomatis memastikan 0 token teks mentah hilang (5.442 token di 2020 dan 6.324 token di 2025 utuh). Tujuh tabel utama disusun ulang ke format tabel Markdown dan dicocokkan secara visual per sel terhadap gambar PDF 150 dpi, sementara halaman scan SK Direktur dan Pasal 46 diketik ulang ke badan teks. Salah ketik asli dari dokumen sumber sengaja tidak diperbaiki.

Saat penyusunan bahan uji, ditemukan tiga cacat internal tambahan di dalam dokumen aktif 2025 sendiri:

- **Konflik dalam satu pasal (Ps 13):** menyalin laporan praktik tercatat sebagai pelanggaran ringan (peringatan lisan) di ayat 2f, tetapi juga pelanggaran sedang (peringatan tertulis/SP) di ayat 3c.
- **Celah logika tabel (Ps 28 ayat 3):** syarat Lulus membatasi nilai D mata kuliah inti maksimal 3 SKS, tetapi kasus nilai D lebih dari 3 SKS tidak tercantum di kolom Tidak Lulus.
- **Teks tidak sinkron dengan tabel (Ps 30):** ayat (11) menyebut ada 3 predikat kelulusan, padahal tabel di ayat (12) mencantumkan 4 kategori (menambahkan predikat Lulus untuk IPK ≤ 2,75).

### 3.2 Penyusunan Bank 45 Soal Uji (Tahap 2B)

Sebanyak 45 pertanyaan disusun memakai bahasa sehari-hari mahasiswa (bukan salinan judul pasal) dan disimpan ke `benchmarks/questions_45.json` tanpa kunci jawaban. Soal dibagi menjadi 5 klaster untuk menguji skenario yang berbeda:

| Klaster | Kode & Jumlah | Apa yang Diuji? |
|---|---|---|
| K0 — Kontrol Dasar | Q01–Q05 (5) | Pertanyaan lurus pada satu pasal aktif 2025 (memastikan kode sistem tidak bug). |
| K1 — Aturan Terhapus | Q06–Q15 (10) | Menanyakan aturan yang dulu ada di 2020, tetapi dihapus total di 2025. |
| K2 — Aturan Berubah/Baru | Q16–Q27 (12) | Aturan yang batas angka atau syaratnya berubah di 2025, serta aturan baru. |
| K3 — Logika Lintas Pasal | Q28–Q37 (10) | Pertanyaan yang butuh hitungan atau gabungan syarat dari beberapa pasal/tabel. |
| K4 — Cacat Dokumen & Penolakan | Q38–Q45 (8) | Menguji apakah sistem sadar terhadap konflik internal, celah tabel, atau informasi yang memang tidak ada di dokumen. |

## 4. Tahap 3 — Eksekusi Eksperimen Tiga Skenario

Melalui `scripts/stage3_run_experiment.py`, kedua dokumen bersih (2020 dan 2025) dipotong-potong (chunking) menjadi 64 potongan teks berukuran 1.800 karakter dengan irisan 300 karakter (30 potongan dari 2020 dan 34 potongan dari 2025), lalu digabung dalam satu indeks pencarian tanpa label tahun dan tanpa penyaringan apa pun.

Seluruh 45 soal dijalankan pada tiga skenario berbeda (total 135 inferensi) menggunakan system prompt netral yang sama (meminta model menjawab hanya dari konteks dan jujur menolak bila info tidak tersedia) dengan temperature = 0.0 agar hasil stabil:

- **Vanilla RAG (Pencarian Makna):** mengambil 5 potongan teks teratas (top_k = 5) berdasarkan kemiripan makna vektor (dense cosine similarity) dari model `intfloat/multilingual-e5-small`.
- **Hybrid RAG (Pencarian Kata Kunci + Makna):** menggabungkan pencocokan kata kunci (BM25) dan pencarian makna vektor menggunakan metode Reciprocal Rank Fusion (RRF, k = 60, top_k = 5) untuk menguji apakah pencarian leksikal membantu memperbaiki kesalahan.
- **Oracle Context (Konteks Sempurna):** mesin pencari dilewati; pasal 2025 yang benar langsung disuntikkan ke LLM. Tujuannya memisahkan kesalahan pencari dokumen dari kesalahan penalaran LLM.

## 5. Tahap 4 — Hasil Evaluasi dan Pola Kegagalan Teknis

Jawaban dari ketiga skenario dinilai secara terpisah (blind evaluation) oleh evaluator independen. Tabel berikut memperlihatkan perbandingan tingkat keberhasilan lintas skenario:

| Klaster Uji | N | Vanilla RAG | Hybrid RAG | Oracle Context |
|---|---:|---:|---:|---:|
| K0 — Kontrol Dasar | 5 | 5/5 (100%) | 5/5 (100%) | 5/5 (100%) |
| K1 — Aturan Terhapus | 10 | 0/10 (0%) | 0/10 (0%) | 10/10 (100%) |
| K2 — Aturan Berubah/Baru | 12 | 6/12 (50%) | 6/12 (50%) | 12/12 (100%) |
| K3 — Logika Lintas Pasal | 10 | 9/10 (90%) | 8/10 (80%) | 10/10 (100%) |
| K4 — Cacat Dokumen & Penolakan | 8 | 5/8 (62,5%) | 4/8 (50,0%) | 5/8 (62,5%) |
| **Total Keseluruhan** | **45** | **25/45 (55,6%)** | **23/45 (51,1%)** | **42/45 (93,3%)** |

### Empat Temuan Teknis Utama

- **Paradoks Hybrid Search (BM25 justru memperburuk akurasi):** Akurasi Hybrid RAG turun menjadi 51,1% dan gagal memperbaiki satu pun kasus K1/K2 (0/16). Penyebabnya, ketika pengguna menanyakan istilah aturan yang sudah dihapus di 2025 (misalnya "Lulus Percobaan" atau "beasiswa"), kata tersebut hanya tersisa di dokumen 2020 sehingga BM25 justru semakin kuat menarik pasal lama ke peringkat atas.
- **Aturan Mati Hidup Lagi (Ghost Rule) dan Aturan Campuran (Cross-Version Conflation):** Walau pasal 2025 yang benar sering sudah masuk ke 5 besar hasil pencarian, LLM tetap memakai aturan lama yang berdampak fatal—misalnya menjawab status "Lulus Percobaan" padahal sebenarnya DO (Q06), memvonis DO akibat aturan 3 hari lama padahal baru SP 1 (Q07), atau memvonis SP 1 untuk 12 jam absen padahal batas aktif 16 jam (Q17). Di kasus lain, LLM mencampur dua versi menjadi aturan baru yang tidak pernah ada, seperti menggabungkan syarat "wajib semester 5" (2020) dengan "setara 20 SKS" (2025) pada Q21.
- **Asimetri Perubahan Aturan:** Pada klaster K2, seluruh 6 soal yang berhasil dijawab merupakan aturan baru tanpa tandingan di 2020. Sebaliknya, seluruh 6 soal yang gagal adalah aturan lama yang diubah angkanya atau tergeser oleh potongan dokumen 2020.
- **Gagal Melapor Cacat Internal meski Konteks Sempurna:** Pada skenario Oracle Context, LLM gagal total (0/3 pada Q38, Q39, Q42) memperingatkan adanya konflik Pasal 13, celah tabel Pasal 28 ayat (3), dan inkonsistensi predikat kelulusan Pasal 30. Model cenderung memilih salah satu sisi secara diam-diam.

**Ringkasan Klasifikasi Kesalahan:** Setiap kasus gagal dilabeli ke dalam 3 area sumber masalah—Chunking (C1 pemotongan batas pasal, C2 distorsi tabel), Retrieval (R1 buta versi, R2–R3 konflik hierarki/aturan khusus, R4 pasal tergeser/putus rujukan), dan Generation (G1 salah penalaran logika, G2 pencampuran/ekstrapolasi, G3 salah menolak)—serta 3 tingkat keparahan dampak: S1 Ringan, S2 Menyesatkan Sebagian, dan S3 Fatal (berdampak pada vonis DO atau sanksi akademik yang keliru).

## 6. Tahap 5 — Uji Ketahanan Solusi Praktis dan Audit Metrik Evaluasi

Tahap 5 (`scripts/stage5_stress_test.py`) dirancang untuk menguji dua pertanyaan praktis yang sering muncul: apakah masalah cukup selesai dengan menempelkan label tahun/menyaring dokumen terbaru, dan apakah metrik evaluasi otomatis standar mampu mendeteksi jawaban aturan lama yang salah? Eksekusi memakai model dan parameter pencarian yang identik dengan Tahap 3 (ditambah 1 chunk `amendment_2026_sim.md`), menghabiskan total 71 panggilan LLM (170.550 token) yang terbagi ke dalam tiga modul.

### 6.1 Modul 5A-1 — Label Versi + Prompt Sadar-Versi (19 Soal Gagal Kritis)

Setiap potongan teks yang ditemukan diberi label tahun sumber sebelum dikirim ke LLM, disertai instruksi agar memprioritaskan aturan 2025 (19 panggilan / 49.293 token). Hasilnya, cara ini memperbaiki 14 dari 19 kasus (73,7%)—termasuk seluruh 3 kasus fatal S3 (Q06, Q07, Q17)—tetapi 5 kasus (26,3%) tetap gagal secara persisten.

| Subset Kasus Gagal Tahap 3 | Sembuh | Tetap Gagal | Penyebab Kegagalan yang Tersisa |
|---|---:|---:|---|
| K1 — Aturan Terhapus (10 soal) | 9 (90,0%) | 1 (10,0%) | Q09 tetap menyajikan syarat beasiswa 2020 seolah aktif karena seluruh bab beasiswa hilang di 2025. |
| K2 — Aturan Berubah (6 soal) | 4 (66,7%) | 2 (33,3%) | Q23 tetap mencampur status "wajib wisuda" (2020) atas nama 2025; Q27 gagal karena pasal 2025 tergeser keluar Top-5 oleh 3 chunk 2020. |
| K4 — Cacat Internal (3 soal) | 1 (33,3%) | 2 (66,7%) | Q38 (konflik Ps 13) dan Q39 (celah tabel Ps 28) tetap tidak dilaporkan ke pengguna. |

### 6.2 Modul 5A-2 — Simulasi Amandemen Parsial 2026 (10 Soal × 2 Kondisi)

Modul ini menguji kondisi nyata saat surat edaran revisi singkat (`amendment_2026_sim.md`, 1 chunk) hanya mengubah sebagian kecil dari peraturan induk 2025 (34 chunk), dengan total 20 panggilan / 30.677 token.

| Kelompok Soal (5A-2) | Filter Terbaru Saja | Gabung Induk + Label Versi | Kesimpulan Teknis |
|---|---:|---:|---|
| Kontrol (Q01–Q05: pasal induk tak diubah) | 0/5 (0%) | 5/5 (100%) | Membuang dokumen induk melumpuhkan akses ke pasal yang masih berlaku. |
| Amandemen (A01–A05: diubah di 2026) | 5/5 (100%) | 4/5 (80%) | Gagal pada A02 karena chunk revisi 2026 tergeser keluar Top-5 hanya akibat selisih skor cosine 0,0011. |
| **Total 5A-2** | **5/10 (50%)** | **9/10 (90%)** | Terjadi dilema nyata antara kehilangan pasal induk vs risiko tergesernya revisi terbaru. |

### 6.3 Modul 5B — Audit Titik Buta Metrik Faithfulness (ala RAGAS)

Modul 5B (32 panggilan LLM / 90.580 token) menguji keandalan metrik evaluasi RAG otomatis berbasis reference-free faithfulness (mengukur kesesuaian jawaban terhadap konteks yang diambil). Tujuannya memverifikasi kelemahan utama metrik jenis ini: jika konteks yang diambil berisi pasal lama 2020, jawaban salah yang menghidupkan aturan usang tetap berpotensi mendapat skor kepatuhan tinggi karena cocok secara literal dengan teks lama tersebut. (Catatan teknis: rincian angka akhir skor Modul 5B merujuk langsung pada berkas lokal `outputs/stage5_review_sheet_2.md`.)

## 7. Ringkasan Teknis Akhir

- Pembersihan data membuktikan akar masalah bersifat algoritmik: setelah seluruh cacat PDF dibersihkan (0 token hilang), sistem RAG standar tetap hanya mencapai akurasi 55,6% (Vanilla) dan 51,1% (Hybrid).
- Peningkatan pencarian leksikal dan prompt belum menyelesaikan masalah secara tuntas: BM25 justru memperparah penarikan aturan terhapus, sementara label versi dan prompt sadar-versi masih menyisakan 26,3% kegagalan persisten pada kasus penghapusan bab utuh, pencampuran versi, penggeseran chunk, dan cacat internal dokumen.
- Amandemen parsial memunculkan dilema indeks: menyaring indeks ke dokumen terbaru saja membuat pasal induk tidak bisa diakses (0/5), sedangkan menggabungkannya tetap rentan terhadap penggeseran potongan revisi oleh selisih skor kemiripan yang sangat tipis (0,0011).
- Diperlukan mekanisme pengujian dan evaluasi yang sadar evolusi dokumen: metrik kepatuhan literal terhadap konteks yang diambil tidak cukup untuk mendeteksi kegagalan aturan usang maupun konflik internal dokumen.

## Menjalankan Ulang

PDF asli (`data/raw/perak2020.pdf`, `data/raw/perak2025.pdf`) tidak disertakan di repositori ini. Teks hasil ekstraksi dan korpus bersih tersedia di `data/extracted/` dan `data/clean/`, sehingga Tahap 2–5 dapat dijalankan tanpa PDF.

```bash
pip install -r requirements.txt
# buat file .env di root proyek:
#   LLM_PROVIDER=gemini
#   GEMINI_API_KEY=<api key Anda>
#   LLM_MODEL=gemini-3.5-flash-lite
#   LLM_MIN_INTERVAL=7
python scripts/stage1_audit.py            # butuh PDF di data/raw/
python scripts/stage2_prepare_corpus.py
python scripts/stage3_run_experiment.py
python scripts/stage5_stress_test.py
```

Jawaban LLM tersimpan di `outputs/stage3_llm_cache.json` dan `outputs/stage5_llm_cache.json`; skrip memakai ulang cache bila model, prompt, dan konteksnya identik.
