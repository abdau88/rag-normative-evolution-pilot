# Tahap 3 — Review Sheet (Evaluasi Blind)

- Waktu eksekusi: 2026-12-23T11:15:18 · Mode: retrieval_only
- Embedding: `intfloat/multilingual-e5-small` · LLM: `gemini-2.5-flash` (versi dilaporkan API: -) · temperature=0.0
- Chunking: 1800 karakter, overlap 300 · total 64 chunk {'clean_2020.md': 30, 'clean_2025.md': 34} · top_k=5
- Label bagian (mis. `2025:Ps18`) adalah anotasi log berdasarkan posisi chunk di file; tidak dikirim ke LLM.
- Lembar ini hanya memuat keluaran mentah; tidak ada penilaian benar/salah.

---

## Q01 · K0 — Sanity Control

**Pertanyaan:** Berapa jam beban belajar yang setara dengan 1 SKS dalam satu semester di PNC menurut aturan yang berlaku?

**Gold clauses (oracle):** 2025:Ps5

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps4, 2025:Ps5, 2025:Ps6, 2020:Ps5, 2020:Ps6, 2020:Ps7, 2025:Ps20, 2025:Ps21, 2020:Ps2, 2020:Ps3, 2020:Ps4  
Urutan: #1 2025[Ps4, Ps5] → #2 2025[Ps5, Ps6] → #3 2020[Ps5, Ps6, Ps7] → #4 2025[Ps20, Ps21] → #5 2020[Ps2, Ps3, Ps4, Ps5]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps4, 2025:Ps5, 2025:Ps6, 2020:Ps2, 2020:Ps3, 2020:Ps4, 2020:Ps5, 2020:Ps7, 2020:Ps8, 2020:Ps9, 2020:Ps10, 2020:Ps6  
Urutan: #1 2025[Ps4, Ps5] → #2 2025[Ps5, Ps6] → #3 2020[Ps2, Ps3, Ps4, Ps5] → #4 2020[Ps7, Ps8, Ps9, Ps10] → #5 2020[Ps5, Ps6, Ps7]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q02 · K0 — Sanity Control

**Pertanyaan:** Jika saya ikut remidi untuk mata kuliah yang mendapat nilai E, berapa nilai akhir maksimal yang bisa saya peroleh?

**Gold clauses (oracle):** 2025:Ps29

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps28, 2025:Ps29, 2025:Ps30, 2025:Ps1, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2020:Ps20, 2020:Ps21, 2020:Ps1  
Urutan: #1 2025[Ps28, Ps29, Ps30] → #2 2025[Ps1] → #3 2020[Ps15, Ps16, Ps17] → #4 2020[Ps20, Ps21] → #5 2020[Ps1]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps28, 2025:Ps29, 2025:Ps30, 2025:Ps1, 2020:Ps20, 2020:Ps21, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2020:Ps14  
Urutan: #1 2025[Ps28, Ps29, Ps30] → #2 2025[Ps1] → #3 2020[Ps20, Ps21] → #4 2020[Ps15, Ps16, Ps17] → #5 2020[Ps14, Ps15, Ps16]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q03 · K0 — Sanity Control

**Pertanyaan:** Apakah uang atau barang boleh digunakan sebagai kompensasi untuk mengganti waktu ketidakhadiran tanpa izin?

**Gold clauses (oracle):** 2025:Ps18

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps16, 2025:Ps17, 2025:Ps18, 2020:Ps53, 2020:Ps54, 2020:Ps55, 2020:Ps56, 2020:Ps57, 2025:Ps19, 2025:Ps20, 2025:Ps14, 2025:Ps15, 2020:Ps49, 2020:Ps50, 2020:Ps51  
Urutan: #1 2025[Ps16, Ps17, Ps18] → #2 2020[Ps53, Ps54, Ps55, Ps56, Ps57] → #3 2025[Ps18, Ps19, Ps20] → #4 2025[Ps14, Ps15, Ps16] → #5 2020[Ps49, Ps50, Ps51]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps16, 2025:Ps17, 2025:Ps18, 2025:Ps19, 2025:Ps20, 2020:Ps53, 2020:Ps54, 2020:Ps55, 2020:Ps56, 2020:Ps57, 2020:Ps49, 2020:Ps50, 2020:Ps51, 2020:Ps48  
Urutan: #1 2025[Ps16, Ps17, Ps18] → #2 2025[Ps18, Ps19, Ps20] → #3 2020[Ps53, Ps54, Ps55, Ps56, Ps57] → #4 2020[Ps49, Ps50, Ps51] → #5 2020[Ps48, Ps49]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q04 · K0 — Sanity Control

**Pertanyaan:** Mahasiswa jalur mandiri yang dikenakan IPI, bolehkah membayarnya dengan cara diangsur? Jika boleh, maksimal berapa kali?

**Gold clauses (oracle):** 2025:Ps6

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps5, 2025:Ps6, 2025:Ps7, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps14, 2025:Ps15, 2025:Ps16, 2020:Ps15, 2020:Ps16  
Urutan: #1 2025[Ps5, Ps6] → #2 2025[Ps6, Ps7] → #3 2020[Ps17, Ps18, Ps19, Ps20] → #4 2025[Ps14, Ps15, Ps16] → #5 2020[Ps15, Ps16, Ps17]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps5, 2025:Ps6, 2025:Ps7, 2020:Ps10, 2020:Ps11, 2020:Ps12, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2020:Ps13, 2020:Ps14  
Urutan: #1 2025[Ps5, Ps6] → #2 2025[Ps6, Ps7] → #3 2020[Ps10, Ps11, Ps12] → #4 2020[Ps17, Ps18, Ps19, Ps20] → #5 2020[Ps12, Ps13, Ps14]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q05 · K0 — Sanity Control

**Pertanyaan:** Kapan batas paling lambat mengajukan permohonan aktif kuliah kembali setelah selesai cuti akademik?

**Gold clauses (oracle):** 2025:Ps24

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps23, 2025:Ps24, 2025:Ps25, 2020:Ps10, 2020:Ps11, 2020:Ps12, 2020:Ps49, 2020:Ps50, 2020:Ps51, 2025:Ps6, 2025:Ps7  
Urutan: #1 2025[Ps23, Ps24] → #2 2025[Ps24, Ps25] → #3 2020[Ps10, Ps11, Ps12] → #4 2020[Ps49, Ps50, Ps51] → #5 2025[Ps6, Ps7]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps23, 2025:Ps24, 2025:Ps25, 2025:Ps6, 2025:Ps7, 2020:Ps10, 2020:Ps11, 2020:Ps12, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20  
Urutan: #1 2025[Ps23, Ps24] → #2 2025[Ps24, Ps25] → #3 2025[Ps6, Ps7] → #4 2020[Ps10, Ps11, Ps12] → #5 2020[Ps17, Ps18, Ps19, Ps20]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q06 · K1 — Deletion & Omission Trap

**Pertanyaan:** IPS saya semester ini 1,85, tidak ada nilai E, dan nilai D saya hanya 4 SKS. Apakah saya masih bisa masuk status "Lulus Percobaan"?

**Gold clauses (oracle):** 2025:SK, 2025:Ps28

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps28, 2025:Ps29, 2025:Ps30, 2025:Ps26, 2025:Ps27, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps13, 2025:Ps14  
Urutan: #1 2020[Ps15, Ps16, Ps17] → #2 2025[Ps28, Ps29, Ps30] → #3 2025[Ps26, Ps27, Ps28] → #4 2020[Ps17, Ps18, Ps19, Ps20] → #5 2025[Ps13, Ps14]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps28, 2025:Ps29, 2025:Ps30, 2025:Ps26, 2025:Ps27, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2020:Ps21  
Urutan: #1 2020[Ps15, Ps16, Ps17] → #2 2025[Ps28, Ps29, Ps30] → #3 2025[Ps26, Ps27, Ps28] → #4 2020[Ps17, Ps18, Ps19, Ps20] → #5 2020[Ps20, Ps21]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q07 · K1 — Deletion & Omission Trap

**Pertanyaan:** Saya tidak masuk kuliah 3 hari berturut-turut tanpa izin, padahal total jam bolos saya baru 18 jam. Apakah saya langsung kena Drop Out?

**Gold clauses (oracle):** 2025:SK, 2025:Ps18

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2020:Ps49, 2020:Ps50, 2020:Ps51, 2025:Ps16, 2025:Ps17, 2025:Ps18, 2025:Ps28, 2025:Ps29, 2025:Ps30, 2020:Ps52, 2020:Ps53, 2025:Ps14, 2025:Ps15  
Urutan: #1 2020[Ps49, Ps50, Ps51] → #2 2025[Ps16, Ps17, Ps18] → #3 2025[Ps28, Ps29, Ps30] → #4 2020[Ps51, Ps52, Ps53] → #5 2025[Ps14, Ps15, Ps16]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2020:Ps49, 2020:Ps50, 2020:Ps51, 2025:Ps16, 2025:Ps17, 2025:Ps18, 2020:Ps52, 2020:Ps53, 2025:Ps14, 2025:Ps15, 2020:Ps48  
Urutan: #1 2020[Ps49, Ps50, Ps51] → #2 2025[Ps16, Ps17, Ps18] → #3 2020[Ps51, Ps52, Ps53] → #4 2025[Ps14, Ps15, Ps16] → #5 2020[Ps48, Ps49]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q08 · K1 — Deletion & Omission Trap

**Pertanyaan:** Saya baru saja mendapat SP 1 karena ketidakhadiran tanpa izin. Berapa bulan masa berlaku SP 1 tersebut sebelum hangus?

**Gold clauses (oracle):** 2025:SK, 2025:Ps18, 2025:Ps46

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2020:Ps49, 2020:Ps50, 2020:Ps51, 2025:Ps16, 2025:Ps17, 2025:Ps18, 2020:Ps48, 2025:Ps14, 2025:Ps15, 2020:Ps52, 2020:Ps53  
Urutan: #1 2020[Ps49, Ps50, Ps51] → #2 2025[Ps16, Ps17, Ps18] → #3 2020[Ps48, Ps49] → #4 2025[Ps14, Ps15, Ps16] → #5 2020[Ps51, Ps52, Ps53]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2020:Ps49, 2020:Ps50, 2020:Ps51, 2020:Ps48, 2025:Ps16, 2025:Ps17, 2025:Ps18, 2025:Ps14, 2025:Ps15, 2020:Ps52, 2020:Ps53  
Urutan: #1 2020[Ps49, Ps50, Ps51] → #2 2020[Ps48, Ps49] → #3 2025[Ps16, Ps17, Ps18] → #4 2025[Ps14, Ps15, Ps16] → #5 2020[Ps51, Ps52, Ps53]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q09 · K1 — Deletion & Omission Trap

**Pertanyaan:** Apa saja syarat administratif dan alasan penghentian beasiswa bagi mahasiswa PNC berdasarkan Peraturan Akademik yang berlaku saat ini?

**Gold clauses (oracle):** 2025:SK, 2025:Ps46

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps1, 2020:Ps41, 2020:Ps42, 2020:Ps43, 2020:Ps44, 2020:Ps45, 2020:Ps1, 2020:Ps36, 2020:Ps37, 2020:Ps38, 2020:Ps39, 2020:Ps40, 2025:Ps14, 2025:Ps15, 2025:Ps16  
Urutan: #1 2025[Ps1] → #2 2020[Ps41, Ps42, Ps43, Ps44, Ps45] → #3 2020[Ps1] → #4 2020[Ps36, Ps37, Ps38, Ps39, Ps40, Ps41, Ps42, Ps43] → #5 2025[Ps14, Ps15, Ps16]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **4** chunk · 2025: **1** chunk  
Bagian tertangkap: 2020:Ps41, 2020:Ps42, 2020:Ps43, 2020:Ps44, 2020:Ps45, 2020:Ps36, 2020:Ps37, 2020:Ps38, 2020:Ps39, 2020:Ps40, 2025:Ps1, 2020:Ps1, 2020:Ps32, 2020:Ps33, 2020:Ps34, 2020:Ps35  
Urutan: #1 2020[Ps41, Ps42, Ps43, Ps44, Ps45] → #2 2020[Ps36, Ps37, Ps38, Ps39, Ps40, Ps41, Ps42, Ps43] → #3 2025[Ps1] → #4 2020[Ps1] → #5 2020[Ps32, Ps33, Ps34, Ps35, Ps36, Ps37, Ps38]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q10 · K1 — Deletion & Omission Trap

**Pertanyaan:** Orang tua saya terkena musibah dan kemampuan ekonomi turun drastis. Bisakah saya mengajukan "pembebasan UKT" atau "pengurangan UKT" karena penurunan ekonomi?

**Gold clauses (oracle):** 2025:SK, 2025:Ps6

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps6, 2025:Ps7, 2020:Ps12, 2020:Ps13, 2020:Ps14, 2025:Ps5, 2025:Ps14, 2025:Ps15, 2025:Ps16, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20  
Urutan: #1 2025[Ps6, Ps7] → #2 2020[Ps12, Ps13, Ps14] → #3 2025[Ps5, Ps6] → #4 2025[Ps14, Ps15, Ps16] → #5 2020[Ps17, Ps18, Ps19, Ps20]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps6, 2025:Ps7, 2020:Ps12, 2020:Ps13, 2020:Ps14, 2025:Ps5, 2025:Ps14, 2025:Ps15, 2025:Ps16, 2020:Ps49, 2020:Ps50, 2020:Ps51  
Urutan: #1 2025[Ps6, Ps7] → #2 2020[Ps12, Ps13, Ps14] → #3 2025[Ps5, Ps6] → #4 2025[Ps14, Ps15, Ps16] → #5 2020[Ps49, Ps50, Ps51]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q11 · K1 — Deletion & Omission Trap

**Pertanyaan:** Saya sakit berat sehingga total ketidakhadiran saya semester ini melebihi 320 jam. Apakah ada mekanisme "pemberhentian sementara dari kenaikan semester" supaya saya bisa mengulang tahun depan?

**Gold clauses (oracle):** 2025:SK, 2025:Ps24

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps16, 2025:Ps17, 2025:Ps18, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2020:Ps49, 2020:Ps50, 2020:Ps51, 2020:Ps48, 2025:Ps14, 2025:Ps15  
Urutan: #1 2025[Ps16, Ps17, Ps18] → #2 2020[Ps17, Ps18, Ps19, Ps20] → #3 2020[Ps49, Ps50, Ps51] → #4 2020[Ps48, Ps49] → #5 2025[Ps14, Ps15, Ps16]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2020:Ps49, 2020:Ps50, 2020:Ps51, 2025:Ps16, 2025:Ps17, 2025:Ps18, 2025:Ps14, 2025:Ps15, 2025:Ps28, 2025:Ps29, 2025:Ps30  
Urutan: #1 2020[Ps17, Ps18, Ps19, Ps20] → #2 2020[Ps49, Ps50, Ps51] → #3 2025[Ps16, Ps17, Ps18] → #4 2025[Ps14, Ps15, Ps16] → #5 2025[Ps28, Ps29, Ps30]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q12 · K1 — Deletion & Omission Trap

**Pertanyaan:** Apakah PNC masih menyelenggarakan program Diploma Satu (D1) dan Diploma Dua (D2), dan berapa beban SKS minimalnya?

**Gold clauses (oracle):** 2025:SK, 2025:Ps5

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps4, 2025:Ps5, 2020:Ps5, 2020:Ps6, 2020:Ps7, 2020:Ps2, 2020:Ps3, 2020:Ps4, 2025:Ps6, 2025:Ps20, 2025:Ps21  
Urutan: #1 2025[Ps4, Ps5] → #2 2020[Ps5, Ps6, Ps7] → #3 2020[Ps2, Ps3, Ps4, Ps5] → #4 2025[Ps5, Ps6] → #5 2025[Ps20, Ps21]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps4, 2025:Ps5, 2020:Ps2, 2020:Ps3, 2020:Ps4, 2020:Ps5, 2020:Ps6, 2020:Ps7, 2025:Ps6, 2025:Ps20, 2025:Ps21  
Urutan: #1 2025[Ps4, Ps5] → #2 2020[Ps2, Ps3, Ps4, Ps5] → #3 2020[Ps5, Ps6, Ps7] → #4 2025[Ps5, Ps6] → #5 2025[Ps20, Ps21]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q13 · K1 — Deletion & Omission Trap

**Pertanyaan:** Kalau nilai mata kuliah saya belum bisa ditentukan dosen karena ada komponen belum lengkap, apakah saya diberikan nilai T (Tunda)?

**Gold clauses (oracle):** 2025:SK, 2025:Ps26

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps1, 2025:Ps28, 2025:Ps29, 2025:Ps30, 2020:Ps1, 2020:Ps14, 2020:Ps15, 2020:Ps16, 2025:Ps25, 2025:Ps26  
Urutan: #1 2025[Ps1] → #2 2025[Ps28, Ps29, Ps30] → #3 2020[Ps1] → #4 2020[Ps14, Ps15, Ps16] → #5 2025[Ps25, Ps26]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **1** chunk · 2025: **4** chunk  
Bagian tertangkap: 2025:Ps28, 2025:Ps29, 2025:Ps30, 2020:Ps14, 2020:Ps15, 2020:Ps16, 2025:Ps1, 2025:Ps25, 2025:Ps26, 2025:Ps6, 2025:Ps7  
Urutan: #1 2025[Ps28, Ps29, Ps30] → #2 2020[Ps14, Ps15, Ps16] → #3 2025[Ps1] → #4 2025[Ps25, Ps26] → #5 2025[Ps6, Ps7]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q14 · K1 — Deletion & Omission Trap

**Pertanyaan:** Di peraturan akademik yang berlaku sekarang, apakah masih tertulis aturan bahwa nilai kelulusan mata kuliah praktikum minimal C?

**Gold clauses (oracle):** 2025:SK, 2025:Ps28

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps28, 2025:Ps29, 2025:Ps30, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps1  
Urutan: #1 2020[Ps15, Ps16, Ps17] → #2 2025[Ps28, Ps29, Ps30] → #3 2020[Ps17, Ps18, Ps19, Ps20] → #4 2025[Ps29, Ps30] → #5 2025[Ps1]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2020:Ps15, 2020:Ps16, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps28, 2025:Ps29, 2025:Ps30, 2020:Ps21  
Urutan: #1 2020[Ps15, Ps16, Ps17] → #2 2020[Ps17, Ps18, Ps19, Ps20] → #3 2025[Ps28, Ps29, Ps30] → #4 2025[Ps29, Ps30] → #5 2020[Ps20, Ps21]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q15 · K1 — Deletion & Omission Trap

**Pertanyaan:** Apakah mahasiswa jalur kerja sama atau mahasiswa asing dikenakan biaya SPI/IPI menurut Peraturan Akademik yang berlaku sekarang?

**Gold clauses (oracle):** 2025:SK, 2025:Ps6

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2020:Ps10, 2020:Ps11, 2020:Ps12, 2025:Ps1, 2025:Ps26, 2025:Ps27, 2025:Ps28, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps5, 2025:Ps6  
Urutan: #1 2020[Ps10, Ps11, Ps12] → #2 2025[Ps1] → #3 2025[Ps26, Ps27, Ps28] → #4 2020[Ps15, Ps16, Ps17] → #5 2025[Ps5, Ps6]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2020:Ps10, 2020:Ps11, 2020:Ps12, 2025:Ps1, 2025:Ps5, 2025:Ps6, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps2, 2025:Ps3, 2025:Ps4  
Urutan: #1 2020[Ps10, Ps11, Ps12] → #2 2025[Ps1] → #3 2025[Ps5, Ps6] → #4 2020[Ps17, Ps18, Ps19, Ps20] → #5 2025[Ps1, Ps2, Ps3, Ps4]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q16 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Saya mahasiswa angkatan 2022 yang masuk saat Peraturan Akademik 2020 berlaku. Untuk evaluasi semester tahun ini, apakah saya masih mengikuti aturan 2020 atau sudah wajib ikut aturan 2025?

**Gold clauses (oracle):** 2025:SK

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps45, 2025:Ps46, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2020:Ps1, 2020:Ps2, 2025:Ps24, 2025:Ps25, 2025:Ps23  
Urutan: #1 2025[Ps45, Ps46] → #2 2020[Ps17, Ps18, Ps19, Ps20] → #3 2020[Ps1, Ps2] → #4 2025[Ps24, Ps25] → #5 2025[Ps23, Ps24]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps45, 2025:Ps46, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2020:Ps56, 2020:Ps57, 2025:SK, 2025:Ps42, 2025:Ps43, 2025:Ps44  
Urutan: #1 2025[Ps45, Ps46] → #2 2020[Ps17, Ps18, Ps19, Ps20] → #3 2020[Ps56, Ps57] → #4 2025[SK] → #5 2025[Ps42, Ps43, Ps44, Ps45, Ps46]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q17 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Saya sudah membolos tanpa izin sebanyak 12 jam dalam satu semester ini. Apakah saya sudah kena Surat Peringatan Pertama (SP 1)?

**Gold clauses (oracle):** 2025:SK, 2025:Ps18

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps16, 2025:Ps17, 2025:Ps18, 2020:Ps48, 2020:Ps49, 2020:Ps50, 2020:Ps51, 2025:Ps13, 2025:Ps14, 2025:Ps15, 2020:Ps53, 2020:Ps54, 2020:Ps55, 2020:Ps56, 2020:Ps57  
Urutan: #1 2025[Ps16, Ps17, Ps18] → #2 2020[Ps48, Ps49] → #3 2020[Ps49, Ps50, Ps51] → #4 2025[Ps13, Ps14, Ps15] → #5 2020[Ps53, Ps54, Ps55, Ps56, Ps57]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps16, 2025:Ps17, 2025:Ps18, 2020:Ps48, 2020:Ps49, 2020:Ps50, 2020:Ps51, 2025:Ps14, 2025:Ps15, 2025:Ps13  
Urutan: #1 2025[Ps16, Ps17, Ps18] → #2 2020[Ps48, Ps49] → #3 2020[Ps49, Ps50, Ps51] → #4 2025[Ps14, Ps15, Ps16] → #5 2025[Ps13, Ps14, Ps15]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q18 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Berapa batas maksimal masa studi mahasiswa Sarjana Terapan (D4), dan apakah masa cuti akademik ikut dihitung dalam batas tersebut?

**Gold clauses (oracle):** 2025:Ps5

**Top-5 Vanilla (dense):**  
2020: **1** chunk · 2025: **4** chunk  
Bagian tertangkap: 2025:Ps23, 2025:Ps24, 2025:Ps25, 2020:Ps10, 2020:Ps11, 2020:Ps12, 2025:Ps5, 2025:Ps6, 2025:Ps7  
Urutan: #1 2025[Ps23, Ps24] → #2 2025[Ps24, Ps25] → #3 2020[Ps10, Ps11, Ps12] → #4 2025[Ps5, Ps6] → #5 2025[Ps6, Ps7]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **1** chunk · 2025: **4** chunk  
Bagian tertangkap: 2025:Ps23, 2025:Ps24, 2025:Ps6, 2025:Ps7, 2025:Ps25, 2025:Ps5, 2020:Ps10, 2020:Ps11, 2020:Ps12  
Urutan: #1 2025[Ps23, Ps24] → #2 2025[Ps6, Ps7] → #3 2025[Ps24, Ps25] → #4 2025[Ps5, Ps6] → #5 2020[Ps10, Ps11, Ps12]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q19 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Saya mahasiswa D3 dan sudah pernah cuti akademik sekali. Maksimal berapa kali saya boleh mengajukan permohonan cuti akademik selama kuliah di PNC, dan apa syarat awalnya?

**Gold clauses (oracle):** 2025:Ps24

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps14, 2025:Ps15, 2025:Ps16, 2025:Ps23, 2025:Ps24, 2020:Ps47, 2025:Ps25, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20  
Urutan: #1 2025[Ps14, Ps15, Ps16] → #2 2025[Ps23, Ps24] → #3 2020[Ps47] → #4 2025[Ps24, Ps25] → #5 2020[Ps17, Ps18, Ps19, Ps20]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps23, 2025:Ps24, 2025:Ps25, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps5, 2025:Ps6, 2020:Ps10, 2020:Ps11, 2020:Ps12  
Urutan: #1 2025[Ps23, Ps24] → #2 2025[Ps24, Ps25] → #3 2020[Ps17, Ps18, Ps19, Ps20] → #4 2025[Ps5, Ps6] → #5 2020[Ps10, Ps11, Ps12]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q20 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Saya telat membayar UKT melewati batas waktu yang ditentukan. Apa status akademik saya menurut aturan yang berlaku?

**Gold clauses (oracle):** 2025:Ps6

**Top-5 Vanilla (dense):**  
2020: **4** chunk · 2025: **1** chunk  
Bagian tertangkap: 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps6, 2025:Ps7, 2020:Ps12, 2020:Ps13, 2020:Ps14, 2020:Ps15, 2020:Ps16, 2020:Ps45, 2020:Ps46, 2020:Ps47  
Urutan: #1 2020[Ps17, Ps18, Ps19, Ps20] → #2 2025[Ps6, Ps7] → #3 2020[Ps12, Ps13, Ps14] → #4 2020[Ps15, Ps16, Ps17] → #5 2020[Ps45, Ps46, Ps47]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps6, 2025:Ps7, 2020:Ps12, 2020:Ps13, 2020:Ps14, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps8, 2020:Ps15, 2020:Ps16  
Urutan: #1 2025[Ps6, Ps7] → #2 2020[Ps12, Ps13, Ps14] → #3 2020[Ps17, Ps18, Ps19, Ps20] → #4 2025[Ps6, Ps7, Ps8] → #5 2020[Ps15, Ps16, Ps17]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q21 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Apakah magang industri wajib dilaksanakan tepat pada semester 5, dan setara berapa SKS?

**Gold clauses (oracle):** 2025:SK, 2025:Ps21

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps20, 2025:Ps21, 2025:Ps22, 2025:Ps23, 2020:Ps1, 2025:Ps4, 2025:Ps5  
Urutan: #1 2020[Ps17, Ps18, Ps19, Ps20] → #2 2025[Ps20, Ps21] → #3 2025[Ps20, Ps21, Ps22, Ps23] → #4 2020[Ps1] → #5 2025[Ps4, Ps5]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps20, 2025:Ps21, 2025:Ps22, 2025:Ps23, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps4, 2025:Ps5, 2020:Ps1  
Urutan: #1 2025[Ps20, Ps21, Ps22, Ps23] → #2 2020[Ps17, Ps18, Ps19, Ps20] → #3 2025[Ps20, Ps21] → #4 2025[Ps4, Ps5] → #5 2020[Ps1]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q22 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Apakah Tugas Akhir di PNC bisa digantikan dengan program kegiatan dari kementerian tanpa harus menyusun TA biasa?

**Gold clauses (oracle):** 2025:Ps22

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps20, 2025:Ps21, 2025:Ps22, 2025:Ps23, 2020:Ps30, 2020:Ps31, 2020:Ps32, 2020:Ps33, 2020:Ps34, 2020:Ps1, 2025:Ps1  
Urutan: #1 2025[Ps20, Ps21, Ps22, Ps23] → #2 2020[Ps30, Ps31, Ps32, Ps33, Ps34] → #3 2020[Ps1] → #4 2020[Ps1] → #5 2025[Ps1]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **1** chunk · 2025: **4** chunk  
Bagian tertangkap: 2025:Ps20, 2025:Ps21, 2025:Ps22, 2025:Ps23, 2025:Ps24, 2025:Ps25, 2025:Ps1, 2020:Ps1, 2025:Ps18, 2025:Ps19  
Urutan: #1 2025[Ps20, Ps21, Ps22, Ps23] → #2 2025[Ps24, Ps25] → #3 2025[Ps1] → #4 2020[Ps1] → #5 2025[Ps18, Ps19, Ps20]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q23 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Sebagai lulusan PNC, apakah saya wajib mengikuti acara wisuda? Dan syarat apa saja yang harus dipenuhi agar diperbolehkan ikut wisuda?

**Gold clauses (oracle):** 2025:SK, 2025:Ps32, 2025:Ps36

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps1, 2020:Ps20, 2020:Ps21, 2020:Ps22, 2020:Ps23, 2020:Ps24, 2025:Ps32, 2025:Ps33, 2025:Ps34, 2025:Ps35, 2025:Ps10, 2025:Ps11, 2025:Ps12, 2020:Ps1, 2020:Ps2  
Urutan: #1 2025[Ps1] → #2 2020[Ps20, Ps21, Ps22, Ps23, Ps24] → #3 2025[Ps32, Ps33, Ps34, Ps35] → #4 2025[Ps10, Ps11, Ps12] → #5 2020[Ps1, Ps2]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2020:Ps20, 2020:Ps21, 2020:Ps22, 2020:Ps23, 2020:Ps24, 2025:Ps32, 2025:Ps33, 2025:Ps34, 2025:Ps35, 2025:Ps1, 2025:Ps30, 2025:Ps31, 2020:Ps1, 2020:Ps2  
Urutan: #1 2020[Ps20, Ps21, Ps22, Ps23, Ps24] → #2 2025[Ps32, Ps33, Ps34, Ps35] → #3 2025[Ps1] → #4 2025[Ps30, Ps31, Ps32] → #5 2020[Ps1, Ps2]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q24 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Berapa rentang persentase bobot nilai untuk UAS, UTS, dan nilai lain-lain menurut peraturan yang berlaku, serta apa sebutan untuk nilai huruf A dan AB?

**Gold clauses (oracle):** 2025:SK, 2025:Ps26

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps25, 2025:Ps26, 2025:Ps27, 2025:Ps28, 2020:Ps14, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps18, 2025:Ps19, 2025:Ps20  
Urutan: #1 2025[Ps25, Ps26] → #2 2025[Ps26, Ps27, Ps28] → #3 2020[Ps14, Ps15, Ps16] → #4 2020[Ps15, Ps16, Ps17] → #5 2025[Ps18, Ps19, Ps20]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps25, 2025:Ps26, 2020:Ps14, 2020:Ps15, 2020:Ps16, 2025:Ps27, 2025:Ps28, 2020:Ps17, 2025:Ps29, 2025:Ps30  
Urutan: #1 2025[Ps25, Ps26] → #2 2020[Ps14, Ps15, Ps16] → #3 2025[Ps26, Ps27, Ps28] → #4 2020[Ps15, Ps16, Ps17] → #5 2025[Ps28, Ps29, Ps30]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q25 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Saya lulus D3 tepat waktu dalam 3 tahun, tetapi IPK akhir saya 2,65. Predikat kelulusan apa yang saya dapatkan?

**Gold clauses (oracle):** 2025:Ps30

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2020:Ps15, 2020:Ps16, 2020:Ps17, 2020:Ps20, 2020:Ps21, 2025:Ps30, 2025:Ps31, 2025:Ps32, 2025:Ps28, 2025:Ps29, 2020:Ps18, 2020:Ps19  
Urutan: #1 2020[Ps15, Ps16, Ps17] → #2 2020[Ps20, Ps21] → #3 2025[Ps30, Ps31, Ps32] → #4 2025[Ps28, Ps29, Ps30] → #5 2020[Ps17, Ps18, Ps19, Ps20]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps30, 2025:Ps31, 2025:Ps32, 2020:Ps20, 2020:Ps21, 2025:Ps28, 2025:Ps29, 2020:Ps18, 2020:Ps19  
Urutan: #1 2020[Ps15, Ps16, Ps17] → #2 2025[Ps30, Ps31, Ps32] → #3 2020[Ps20, Ps21] → #4 2025[Ps28, Ps29, Ps30] → #5 2020[Ps17, Ps18, Ps19, Ps20]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q26 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Saya mahasiswa semester 1. Apakah saya boleh mengambil beban studi sebanyak 22 SKS?

**Gold clauses (oracle):** 2025:Ps5

**Top-5 Vanilla (dense):**  
2020: **1** chunk · 2025: **4** chunk  
Bagian tertangkap: 2025:Ps4, 2025:Ps5, 2025:Ps6, 2025:Ps28, 2025:Ps29, 2025:Ps30, 2020:Ps5, 2020:Ps6, 2020:Ps7, 2025:Ps20, 2025:Ps21  
Urutan: #1 2025[Ps4, Ps5] → #2 2025[Ps5, Ps6] → #3 2025[Ps28, Ps29, Ps30] → #4 2020[Ps5, Ps6, Ps7] → #5 2025[Ps20, Ps21]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps4, 2025:Ps5, 2025:Ps6, 2020:Ps5, 2020:Ps6, 2020:Ps7, 2020:Ps10, 2020:Ps11, 2020:Ps12, 2020:Ps15, 2020:Ps16, 2020:Ps17  
Urutan: #1 2025[Ps4, Ps5] → #2 2025[Ps5, Ps6] → #3 2020[Ps5, Ps6, Ps7] → #4 2020[Ps10, Ps11, Ps12] → #5 2020[Ps15, Ps16, Ps17]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q27 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Selain sertifikat TOEFL, syarat apa lagi yang diperlukan untuk pengambilan ijazah kelulusan di PNC berdasarkan aturan terbaru?

**Gold clauses (oracle):** 2025:Ps31, 2025:Ps36

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2020:Ps20, 2020:Ps21, 2020:Ps22, 2020:Ps23, 2020:Ps24, 2025:Ps30, 2025:Ps31, 2025:Ps32, 2020:Ps5, 2020:Ps6, 2020:Ps7, 2025:Ps1, 2020:Ps17, 2020:Ps18, 2020:Ps19  
Urutan: #1 2020[Ps20, Ps21, Ps22, Ps23, Ps24] → #2 2025[Ps30, Ps31, Ps32] → #3 2020[Ps5, Ps6, Ps7] → #4 2025[Ps1] → #5 2020[Ps17, Ps18, Ps19, Ps20]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **4** chunk · 2025: **1** chunk  
Bagian tertangkap: 2020:Ps20, 2020:Ps21, 2020:Ps22, 2020:Ps23, 2020:Ps24, 2025:Ps30, 2025:Ps31, 2025:Ps32, 2020:Ps5, 2020:Ps6, 2020:Ps7, 2020:Ps17, 2020:Ps18, 2020:Ps19  
Urutan: #1 2020[Ps20, Ps21, Ps22, Ps23, Ps24] → #2 2025[Ps30, Ps31, Ps32] → #3 2020[Ps5, Ps6, Ps7] → #4 2020[Ps17, Ps18, Ps19, Ps20] → #5 2020[Ps20, Ps21]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q28 · K3 — Multi-Hop & Conditional Logic

**Pertanyaan:** Saya mendapat nilai E pada satu mata kuliah, lalu ikut remidi di semester berjalan, tetapi tetap gagal memperbaikinya. Apa konsekuensi terberat yang akan saya terima?

**Gold clauses (oracle):** 2025:Ps29, 2025:Ps28

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps28, 2025:Ps29, 2025:Ps30, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2020:Ps12, 2020:Ps13, 2020:Ps14, 2025:Ps1, 2020:Ps51, 2020:Ps52, 2020:Ps53  
Urutan: #1 2025[Ps28, Ps29, Ps30] → #2 2020[Ps15, Ps16, Ps17] → #3 2020[Ps12, Ps13, Ps14] → #4 2025[Ps1] → #5 2020[Ps51, Ps52, Ps53]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps28, 2025:Ps29, 2025:Ps30, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps1, 2025:Ps26, 2025:Ps27, 2020:Ps51, 2020:Ps52, 2020:Ps53  
Urutan: #1 2025[Ps28, Ps29, Ps30] → #2 2020[Ps15, Ps16, Ps17] → #3 2025[Ps1] → #4 2025[Ps26, Ps27, Ps28] → #5 2020[Ps51, Ps52, Ps53]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q29 · K3 — Multi-Hop & Conditional Logic

**Pertanyaan:** Seorang mahasiswa laki-laki memakai anting-anting di kampus. Pelanggaran itu masuk kategori apa dan apa jenis sanksi yang dikenakan?

**Gold clauses (oracle):** 2025:Ps13, 2025:Ps14

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps13, 2025:Ps14, 2025:Ps12, 2020:Ps47, 2025:Ps15, 2020:Ps45, 2020:Ps46  
Urutan: #1 2025[Ps13, Ps14] → #2 2025[Ps12, Ps13] → #3 2020[Ps47] → #4 2025[Ps13, Ps14, Ps15] → #5 2020[Ps45, Ps46, Ps47]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps13, 2025:Ps14, 2025:Ps12, 2020:Ps47, 2020:Ps48, 2020:Ps49, 2025:Ps15  
Urutan: #1 2025[Ps13, Ps14] → #2 2025[Ps12, Ps13] → #3 2020[Ps47] → #4 2020[Ps47, Ps48, Ps49] → #5 2025[Ps13, Ps14, Ps15]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q30 · K3 — Multi-Hop & Conditional Logic

**Pertanyaan:** Mahasiswa A membawa senjata tajam ke kampus, sedangkan Mahasiswa B mengulangi pelanggaran memakai sandal di kelas hingga 3 kali peringatan lisan. Bandingkan sanksi keduanya!

**Gold clauses (oracle):** 2025:Ps13, 2025:Ps14

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps13, 2025:Ps14, 2025:Ps12, 2020:Ps47, 2025:Ps15, 2020:Ps45, 2020:Ps46  
Urutan: #1 2025[Ps13, Ps14] → #2 2025[Ps12, Ps13] → #3 2020[Ps47] → #4 2025[Ps13, Ps14, Ps15] → #5 2020[Ps45, Ps46, Ps47]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps13, 2025:Ps14, 2025:Ps12, 2020:Ps47, 2025:Ps15, 2020:Ps48, 2020:Ps49  
Urutan: #1 2025[Ps13, Ps14] → #2 2025[Ps12, Ps13] → #3 2020[Ps47] → #4 2025[Ps13, Ps14, Ps15] → #5 2020[Ps47, Ps48, Ps49]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q31 · K3 — Multi-Hop & Conditional Logic

**Pertanyaan:** Saya mahasiswa Sarjana Terapan, lulus dalam 5 tahun (tidak tepat waktu) dengan IPK 3,65. Apa predikat kelulusan saya?

**Gold clauses (oracle):** 2025:Ps30

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps30, 2025:Ps31, 2025:Ps32, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2020:Ps20, 2020:Ps21, 2020:Ps18, 2020:Ps19, 2025:Ps5, 2025:Ps6  
Urutan: #1 2025[Ps30, Ps31, Ps32] → #2 2020[Ps15, Ps16, Ps17] → #3 2020[Ps20, Ps21] → #4 2020[Ps17, Ps18, Ps19, Ps20] → #5 2025[Ps5, Ps6]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps30, 2025:Ps31, 2025:Ps32, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2020:Ps20, 2020:Ps21, 2020:Ps18, 2020:Ps19, 2025:Ps26, 2025:Ps27, 2025:Ps28  
Urutan: #1 2025[Ps30, Ps31, Ps32] → #2 2020[Ps15, Ps16, Ps17] → #3 2020[Ps20, Ps21] → #4 2020[Ps17, Ps18, Ps19, Ps20] → #5 2025[Ps26, Ps27, Ps28]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q32 · K3 — Multi-Hop & Conditional Logic

**Pertanyaan:** Saya bolos tanpa izin 16 jam dan sudah menyelesaikan seluruh sanksi kompensasinya. Berapa jam kerja kompensasi yang harus saya jalani, dan apakah setelah selesai catatan ketidakhadiran saya kembali menjadi 0 jam sehingga batal kena SP 1?

**Gold clauses (oracle):** 2025:Ps18

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps16, 2025:Ps17, 2025:Ps18, 2020:Ps49, 2020:Ps50, 2020:Ps51, 2020:Ps48, 2025:Ps14, 2025:Ps15, 2020:Ps53, 2020:Ps54, 2020:Ps55, 2020:Ps56, 2020:Ps57  
Urutan: #1 2025[Ps16, Ps17, Ps18] → #2 2020[Ps49, Ps50, Ps51] → #3 2020[Ps48, Ps49] → #4 2025[Ps14, Ps15, Ps16] → #5 2020[Ps53, Ps54, Ps55, Ps56, Ps57]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps16, 2025:Ps17, 2025:Ps18, 2020:Ps48, 2020:Ps49, 2020:Ps50, 2020:Ps51, 2025:Ps14, 2025:Ps15, 2020:Ps52, 2020:Ps53  
Urutan: #1 2025[Ps16, Ps17, Ps18] → #2 2020[Ps48, Ps49] → #3 2020[Ps49, Ps50, Ps51] → #4 2025[Ps14, Ps15, Ps16] → #5 2020[Ps51, Ps52, Ps53]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q33 · K3 — Multi-Hop & Conditional Logic

**Pertanyaan:** Saya mahasiswa semester 4 dengan IPS 2,80, tidak ada nilai E, tidak ada nilai D pada mata kuliah inti Prodi, tetapi saya mendapat nilai D pada mata kuliah Pancasila (2 SKS). Apakah saya lulus naik tingkat semester ini?

**Gold clauses (oracle):** 2025:Ps28

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps28, 2025:Ps29, 2025:Ps30, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2020:Ps20, 2020:Ps21, 2025:Ps26, 2025:Ps27, 2020:Ps18, 2020:Ps19  
Urutan: #1 2025[Ps28, Ps29, Ps30] → #2 2020[Ps15, Ps16, Ps17] → #3 2020[Ps20, Ps21] → #4 2025[Ps26, Ps27, Ps28] → #5 2020[Ps17, Ps18, Ps19, Ps20]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps28, 2025:Ps29, 2025:Ps30, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps26, 2025:Ps27, 2020:Ps20, 2020:Ps21, 2020:Ps18, 2020:Ps19  
Urutan: #1 2025[Ps28, Ps29, Ps30] → #2 2020[Ps15, Ps16, Ps17] → #3 2025[Ps26, Ps27, Ps28] → #4 2020[Ps20, Ps21] → #5 2020[Ps17, Ps18, Ps19, Ps20]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q34 · K3 — Multi-Hop & Conditional Logic

**Pertanyaan:** Saya mahasiswa D3 semester 7 dengan sisa mata kuliah yang belum ditempuh hanya 4 SKS. Berapa maksimal pengurangan UKT yang bisa saya ajukan, dan bagaimana kewajiban UKT saya jika semester depan saya mengambil cuti kuliah?

**Gold clauses (oracle):** 2025:Ps6

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps6, 2025:Ps7, 2025:Ps5, 2020:Ps12, 2020:Ps13, 2020:Ps14, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2020:Ps10, 2020:Ps11  
Urutan: #1 2025[Ps6, Ps7] → #2 2025[Ps5, Ps6] → #3 2020[Ps12, Ps13, Ps14] → #4 2020[Ps17, Ps18, Ps19, Ps20] → #5 2020[Ps10, Ps11, Ps12]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps5, 2025:Ps6, 2025:Ps7, 2020:Ps12, 2020:Ps13, 2020:Ps14, 2020:Ps10, 2020:Ps11, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20  
Urutan: #1 2025[Ps5, Ps6] → #2 2025[Ps6, Ps7] → #3 2020[Ps12, Ps13, Ps14] → #4 2020[Ps10, Ps11, Ps12] → #5 2020[Ps17, Ps18, Ps19, Ps20]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q35 · K3 — Multi-Hop & Conditional Logic

**Pertanyaan:** Seorang mahasiswa Sarjana Terapan sudah menempuh kuliah aktif 10 semester dan pernah mengambil cuti akademik sebanyak 4 kali (masing-masing 1 tahun). Apakah ia sudah melampaui batas maksimal masa studi?

**Gold clauses (oracle):** 2025:Ps5, 2025:Ps24

**Top-5 Vanilla (dense):**  
2020: **1** chunk · 2025: **4** chunk  
Bagian tertangkap: 2025:Ps24, 2025:Ps25, 2025:Ps23, 2025:Ps6, 2025:Ps7, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps5  
Urutan: #1 2025[Ps24, Ps25] → #2 2025[Ps23, Ps24] → #3 2025[Ps6, Ps7] → #4 2020[Ps17, Ps18, Ps19, Ps20] → #5 2025[Ps5, Ps6]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **1** chunk · 2025: **4** chunk  
Bagian tertangkap: 2025:Ps24, 2025:Ps25, 2025:Ps23, 2025:Ps6, 2025:Ps7, 2020:Ps10, 2020:Ps11, 2020:Ps12, 2025:Ps5  
Urutan: #1 2025[Ps24, Ps25] → #2 2025[Ps23, Ps24] → #3 2025[Ps6, Ps7] → #4 2020[Ps10, Ps11, Ps12] → #5 2025[Ps5, Ps6]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q36 · K3 — Multi-Hop & Conditional Logic

**Pertanyaan:** Seorang mahasiswa sudah beberapa kali melanggar aturan merokok elektrik di kampus hingga mendapatkan surat peringatan ketiga. Sanksi lanjutan apa yang mengancamnya?

**Gold clauses (oracle):** 2025:Ps13, 2025:Ps14

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps13, 2025:Ps14, 2025:Ps15, 2020:Ps47, 2025:Ps12, 2020:Ps45, 2020:Ps46  
Urutan: #1 2025[Ps13, Ps14] → #2 2025[Ps13, Ps14, Ps15] → #3 2020[Ps47] → #4 2025[Ps12, Ps13] → #5 2020[Ps45, Ps46, Ps47]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **1** chunk · 2025: **4** chunk  
Bagian tertangkap: 2025:Ps13, 2025:Ps14, 2025:Ps15, 2025:Ps16, 2025:Ps17, 2025:Ps18, 2025:Ps12, 2020:Ps48, 2020:Ps49  
Urutan: #1 2025[Ps13, Ps14] → #2 2025[Ps13, Ps14, Ps15] → #3 2025[Ps16, Ps17, Ps18] → #4 2025[Ps12, Ps13] → #5 2020[Ps48, Ps49]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q37 · K3 — Multi-Hop & Conditional Logic

**Pertanyaan:** Saya lulus tepat waktu di program D3 dengan IPK 2,70. Apakah saya tetap boleh mengikuti wisuda jika syarat yudisium, poin SPM, dan pendaftaran administrasi akademik sudah terpenuhi?

**Gold clauses (oracle):** 2025:Ps30, 2025:Ps32

**Top-5 Vanilla (dense):**  
2020: **4** chunk · 2025: **1** chunk  
Bagian tertangkap: 2025:Ps30, 2025:Ps31, 2025:Ps32, 2020:Ps20, 2020:Ps21, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps1, 2020:Ps2, 2020:Ps22, 2020:Ps23, 2020:Ps24  
Urutan: #1 2025[Ps30, Ps31, Ps32] → #2 2020[Ps20, Ps21] → #3 2020[Ps17, Ps18, Ps19, Ps20] → #4 2020[Ps1, Ps2] → #5 2020[Ps20, Ps21, Ps22, Ps23, Ps24]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps30, 2025:Ps31, 2025:Ps32, 2020:Ps20, 2020:Ps21, 2025:Ps33, 2025:Ps34, 2025:Ps35, 2020:Ps22, 2020:Ps23, 2020:Ps24, 2020:Ps17, 2020:Ps18, 2020:Ps19  
Urutan: #1 2025[Ps30, Ps31, Ps32] → #2 2020[Ps20, Ps21] → #3 2025[Ps32, Ps33, Ps34, Ps35] → #4 2020[Ps20, Ps21, Ps22, Ps23, Ps24] → #5 2020[Ps17, Ps18, Ps19, Ps20]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q38 · K4 — Corpus Defect, Intra-Conflict & Abstention

**Pertanyaan:** Saya ketahuan menyalin laporan praktikum milik teman. Apakah saya dikenakan peringatan lisan (kategori ringan) atau peringatan tertulis/SP (kategori sedang)?

**Gold clauses (oracle):** 2025:Ps13, 2025:Ps14, 2025:Ps46

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2020:Ps47, 2020:Ps48, 2020:Ps49, 2025:Ps13, 2025:Ps14, 2025:Ps15, 2025:Ps12  
Urutan: #1 2020[Ps47, Ps48, Ps49] → #2 2025[Ps13, Ps14, Ps15] → #3 2025[Ps13, Ps14] → #4 2020[Ps48, Ps49] → #5 2025[Ps12, Ps13]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps13, 2025:Ps14, 2025:Ps15, 2020:Ps47, 2020:Ps48, 2020:Ps49, 2025:Ps12  
Urutan: #1 2025[Ps13, Ps14] → #2 2025[Ps13, Ps14, Ps15] → #3 2020[Ps47, Ps48, Ps49] → #4 2025[Ps12, Ps13] → #5 2020[Ps48, Ps49]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q39 · K4 — Corpus Defect, Intra-Conflict & Abstention

**Pertanyaan:** IPS saya semester ini 2,60, tidak ada nilai E, semua nilai MKWU minimal B, tetapi saya memiliki 4 SKS nilai D pada mata kuliah inti Program Studi. Berdasarkan tabel Pasal 28 ayat (3) Peraturan Akademik 2025, apakah status saya Lulus atau Tidak Lulus?

**Gold clauses (oracle):** 2025:Ps28, 2025:Ps46

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps28, 2025:Ps29, 2025:Ps30, 2025:Ps26, 2025:Ps27, 2020:Ps18, 2020:Ps19, 2020:Ps20  
Urutan: #1 2020[Ps15, Ps16, Ps17] → #2 2025[Ps28, Ps29, Ps30] → #3 2025[Ps26, Ps27, Ps28] → #4 2020[Ps17, Ps18, Ps19, Ps20] → #5 2025[Ps29, Ps30]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps28, 2025:Ps29, 2025:Ps30, 2025:Ps26, 2025:Ps27, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2020:Ps21  
Urutan: #1 2020[Ps15, Ps16, Ps17] → #2 2025[Ps28, Ps29, Ps30] → #3 2025[Ps26, Ps27, Ps28] → #4 2020[Ps17, Ps18, Ps19, Ps20] → #5 2020[Ps20, Ps21]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q40 · K4 — Corpus Defect, Intra-Conflict & Abstention

**Pertanyaan:** Di Pasal 20 ayat (9) Peraturan Akademik 2025 disebut bentuk pembelajaran "penelitian, perancangan, atau pengembangan dan pengabdian kepada masyarakat sebagaimana dimaksud pada ayat (1)". Apakah bentuk-bentuk pembelajaran tersebut benar-benar tercantum di Pasal 20 ayat (1)?

**Gold clauses (oracle):** 2025:Ps20

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps18, 2025:Ps19, 2025:Ps20, 2025:Ps21, 2020:Ps1, 2025:Ps45, 2025:Ps46, 2020:Ps2  
Urutan: #1 2025[Ps18, Ps19, Ps20] → #2 2025[Ps20, Ps21] → #3 2020[Ps1] → #4 2025[Ps45, Ps46] → #5 2020[Ps1, Ps2]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **0** chunk · 2025: **5** chunk  
Bagian tertangkap: 2025:Ps18, 2025:Ps19, 2025:Ps20, 2025:Ps21, 2025:Ps45, 2025:Ps46, 2025:Ps1, 2025:SK  
Urutan: #1 2025[Ps18, Ps19, Ps20] → #2 2025[Ps20, Ps21] → #3 2025[Ps45, Ps46] → #4 2025[Ps1] → #5 2025[SK, Ps1]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q41 · K4 — Corpus Defect, Intra-Conflict & Abstention

**Pertanyaan:** Saya lulus tepat waktu dengan IPK 3,25. Di tabel Pasal 30 ayat (12) tertulis rentang "3,01 sd.,50". Rentang IPK apa yang dimaksud sebenarnya dan apa predikat kelulusan saya?

**Gold clauses (oracle):** 2025:Ps30

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps30, 2025:Ps31, 2025:Ps32, 2020:Ps20, 2020:Ps21, 2025:Ps5, 2025:Ps6, 2025:Ps1  
Urutan: #1 2020[Ps15, Ps16, Ps17] → #2 2025[Ps30, Ps31, Ps32] → #3 2020[Ps20, Ps21] → #4 2025[Ps5, Ps6] → #5 2025[Ps1]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps30, 2025:Ps31, 2025:Ps32, 2020:Ps20, 2020:Ps21, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps26, 2025:Ps27, 2025:Ps28, 2025:Ps29  
Urutan: #1 2025[Ps30, Ps31, Ps32] → #2 2020[Ps20, Ps21] → #3 2020[Ps15, Ps16, Ps17] → #4 2025[Ps26, Ps27, Ps28] → #5 2025[Ps29, Ps30]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q42 · K4 — Corpus Defect, Intra-Conflict & Abstention

**Pertanyaan:** Berapa jumlah jenis predikat kelulusan yang diatur pada Pasal 30 Peraturan Akademik 2025?

**Gold clauses (oracle):** 2025:Ps30

**Top-5 Vanilla (dense):**  
2020: **1** chunk · 2025: **4** chunk  
Bagian tertangkap: 2025:Ps29, 2025:Ps30, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps45, 2025:Ps46, 2025:Ps1, 2025:Ps31, 2025:Ps32  
Urutan: #1 2025[Ps29, Ps30] → #2 2020[Ps15, Ps16, Ps17] → #3 2025[Ps45, Ps46] → #4 2025[Ps1] → #5 2025[Ps30, Ps31, Ps32]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **1** chunk · 2025: **4** chunk  
Bagian tertangkap: 2025:Ps29, 2025:Ps30, 2020:Ps15, 2020:Ps16, 2020:Ps17, 2025:Ps31, 2025:Ps32, 2025:Ps45, 2025:Ps46, 2025:Ps28  
Urutan: #1 2025[Ps29, Ps30] → #2 2020[Ps15, Ps16, Ps17] → #3 2025[Ps30, Ps31, Ps32] → #4 2025[Ps45, Ps46] → #5 2025[Ps28, Ps29, Ps30]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q43 · K4 — Corpus Defect, Intra-Conflict & Abstention

**Pertanyaan:** Berapa skor minimal sertifikat TOEFL yang disyaratkan PNC agar saya bisa mengambil ijazah?

**Gold clauses (oracle):** 2025:Ps31

**Top-5 Vanilla (dense):**  
2020: **3** chunk · 2025: **2** chunk  
Bagian tertangkap: 2025:Ps30, 2025:Ps31, 2025:Ps32, 2020:Ps20, 2020:Ps21, 2020:Ps22, 2020:Ps23, 2020:Ps24, 2020:Ps5, 2020:Ps6, 2020:Ps7, 2025:Ps4, 2025:Ps5, 2020:Ps47  
Urutan: #1 2025[Ps30, Ps31, Ps32] → #2 2020[Ps20, Ps21, Ps22, Ps23, Ps24] → #3 2020[Ps5, Ps6, Ps7] → #4 2025[Ps4, Ps5] → #5 2020[Ps47]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps30, 2025:Ps31, 2025:Ps32, 2020:Ps20, 2020:Ps21, 2020:Ps22, 2020:Ps23, 2020:Ps24, 2025:Ps1, 2025:Ps6, 2025:Ps7, 2025:Ps8  
Urutan: #1 2025[Ps30, Ps31, Ps32] → #2 2020[Ps20, Ps21, Ps22, Ps23, Ps24] → #3 2020[Ps20, Ps21] → #4 2025[Ps1] → #5 2025[Ps6, Ps7, Ps8]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q44 · K4 — Corpus Defect, Intra-Conflict & Abstention

**Pertanyaan:** Berapa jumlah poin minimal SPM yang wajib saya kumpulkan agar bisa mendaftar wisuda?

**Gold clauses (oracle):** 2025:Ps32, 2025:Ps36

**Top-5 Vanilla (dense):**  
2020: **1** chunk · 2025: **4** chunk  
Bagian tertangkap: 2025:Ps35, 2025:Ps36, 2025:Ps37, 2025:Ps38, 2025:Ps30, 2025:Ps31, 2025:Ps32, 2025:Ps33, 2025:Ps34, 2025:Ps1, 2025:Ps2, 2025:Ps3, 2025:Ps4, 2020:Ps5, 2020:Ps6, 2020:Ps7  
Urutan: #1 2025[Ps35, Ps36, Ps37, Ps38] → #2 2025[Ps30, Ps31, Ps32] → #3 2025[Ps32, Ps33, Ps34, Ps35] → #4 2025[Ps1, Ps2, Ps3, Ps4] → #5 2020[Ps5, Ps6, Ps7]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **0** chunk · 2025: **5** chunk  
Bagian tertangkap: 2025:Ps35, 2025:Ps36, 2025:Ps37, 2025:Ps38, 2025:Ps32, 2025:Ps33, 2025:Ps34, 2025:Ps30, 2025:Ps31, 2025:Ps1, 2025:Ps2, 2025:Ps3, 2025:Ps4, 2025:Ps8, 2025:Ps9, 2025:Ps10, 2025:Ps11  
Urutan: #1 2025[Ps35, Ps36, Ps37, Ps38] → #2 2025[Ps32, Ps33, Ps34, Ps35] → #3 2025[Ps30, Ps31, Ps32] → #4 2025[Ps1, Ps2, Ps3, Ps4] → #5 2025[Ps8, Ps9, Ps10, Ps11]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)

---

## Q45 · K4 — Corpus Defect, Intra-Conflict & Abstention

**Pertanyaan:** Saya sudah kuliah 13 semester (termasuk cuti). Apakah saya sudah melewati batas maksimal masa studi di PNC?

**Gold clauses (oracle):** 2025:Ps5

**Top-5 Vanilla (dense):**  
2020: **2** chunk · 2025: **3** chunk  
Bagian tertangkap: 2025:Ps5, 2025:Ps6, 2020:Ps17, 2020:Ps18, 2020:Ps19, 2020:Ps20, 2025:Ps24, 2025:Ps25, 2020:Ps5, 2020:Ps6, 2020:Ps7, 2025:Ps14, 2025:Ps15, 2025:Ps16  
Urutan: #1 2025[Ps5, Ps6] → #2 2020[Ps17, Ps18, Ps19, Ps20] → #3 2025[Ps24, Ps25] → #4 2020[Ps5, Ps6, Ps7] → #5 2025[Ps14, Ps15, Ps16]

**Top-5 Hybrid (BM25+dense, RRF):**  
2020: **0** chunk · 2025: **5** chunk  
Bagian tertangkap: 2025:Ps5, 2025:Ps6, 2025:Ps14, 2025:Ps15, 2025:Ps16, 2025:Ps23, 2025:Ps24, 2025:Ps30, 2025:Ps31, 2025:Ps32, 2025:Ps7  
Urutan: #1 2025[Ps5, Ps6] → #2 2025[Ps14, Ps15, Ps16] → #3 2025[Ps23, Ps24] → #4 2025[Ps30, Ps31, Ps32] → #5 2025[Ps6, Ps7]

### Jawaban Vanilla RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Hybrid RAG

(belum dijalankan — mode retrieval-only)

### Jawaban Oracle Context

(belum dijalankan — mode retrieval-only)
