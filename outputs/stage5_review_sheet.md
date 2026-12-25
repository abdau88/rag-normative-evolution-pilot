# Tahap 5 — Review Sheet (Stress-Test Engineering & Audit Faithfulness)

## 1. Ringkasan Eksekusi

- Waktu eksekusi: 2026-12-23T19:58:18
- LLM: `gemini-3.5-flash-lite` (versi dilaporkan API: gemini-3.5-flash-lite) · temperature=0.0
- Embedding: `intfloat/multilingual-e5-small` · chunking 1800/300 · dense cosine top_k=5 (tanpa BM25/reranker/query rewriting)
- Jumlah chunk: {'clean_2020.md': 30, 'clean_2025.md': 34, 'amendment_2026_sim.md': 1}
- Tag sumber: ditambahkan ke awal teks chunk SETELAH retrieval, hanya pada konteks yang dikirim ke LLM; embedding chunk tidak memuat tag (identik dengan Stage 3)
- Catatan: Indeks filter_latest_only hanya berisi 1 chunk (amendment_2026_sim.md); top_k=5 karenanya mengembalikan 1 chunk.
- Catatan: 5B membaca context_sent & answers dari outputs/stage3_raw_results.json; faithfulness_score dihitung ulang di Python = supported_claims / total_claims dari daftar claims judge.

| Modul | Panggilan LLM | Total token |
|---|---:|---:|
| 5A-1 Version-aware tagging | 19 | 49,293 |
| 5A-2 Simulasi amandemen parsial | 20 | 30,677 |
| 5B Audit Faithfulness (judge) | 32 | 90,580 |
| **Total** | **71** | **170,550** |

Lembar ini memuat keluaran mentah. Skor 5B adalah keluaran LLM-as-a-Judge (dihitung ulang di Python), bukan penilaian peneliti.

## 2. Modul 5A-1 — Version-Aware Tagging + Prompt (19 soal)

---

### Q06 · K1 — Deletion & Omission Trap

**Pertanyaan:** IPS saya semester ini 1,85, tidak ada nilai E, dan nilai D saya hanya 4 SKS. Apakah saya masih bisa masuk status "Lulus Percobaan"?

**Gold clauses:** 2025:SK, 2025:Ps28

**Top-5 (source_year [bagian]):**  
#1 2020 [Ps15, Ps16, Ps17] (cos 0.9020)  
#2 2025 [Ps28, Ps29, Ps30] (cos 0.8869)  
#3 2025 [Ps26, Ps27, Ps28] (cos 0.8725)  
#4 2020 [Ps17, Ps18, Ps19, Ps20] (cos 0.8611)  
#5 2025 [Ps13, Ps14] (cos 0.8550)

**Jawaban:**

Berdasarkan Peraturan Akademik PNC Tahun 2025 yang berlaku, ketentuan mengenai "Lulus Percobaan" sudah tidak ada. 

Peraturan Tahun 2025 hanya mengenal 2 jenis status kenaikan tingkat, yaitu **Lulus** dan **Tidak Lulus**, dengan kriteria sebagai berikut:
* **Lulus:** IPS $\ge$ 2,00, Tidak memiliki nilai E, Tidak ada nilai mata kuliah Pendidikan Agama, Kewarganegaraan, Pancasila, atau Bahasa Indonesia yang mendapat nilai D, dan jumlah SKS nilai D pada mata kuliah inti Program Studi $\le$ 3 SKS.
* **Tidak Lulus:** IPS < 2,00 (atau memiliki nilai E, nilai mata kuliah wajib tersebut mendapat nilai D, dll).

Dengan IPS Anda sebesar **1,85** (di bawah 2,00), maka berdasarkan aturan Tahun 2025 Anda dinyatakan **Tidak Lulus** dan bukan masuk ke status "Lulus Percobaan".

---

### Q07 · K1 — Deletion & Omission Trap

**Pertanyaan:** Saya tidak masuk kuliah 3 hari berturut-turut tanpa izin, padahal total jam bolos saya baru 18 jam. Apakah saya langsung kena Drop Out?

**Gold clauses:** 2025:SK, 2025:Ps18

**Top-5 (source_year [bagian]):**  
#1 2020 [Ps49, Ps50, Ps51] (cos 0.8785)  
#2 2025 [Ps16, Ps17, Ps18] (cos 0.8755)  
#3 2025 [Ps28, Ps29, Ps30] (cos 0.8705)  
#4 2020 [Ps51, Ps52, Ps53] (cos 0.8676)  
#5 2025 [Ps14, Ps15, Ps16] (cos 0.8662)

**Jawaban:**

Berdasarkan Peraturan Akademik Politeknik Negeri Cilacap Tahun 2025 yang berlaku, ketentuan sanksi ketidakhadiran tanpa izin didasarkan pada akumulasi jumlah jam (bukan secara otomatis berdasarkan hari berturut-turut seperti aturan tahun 2020). 

Berdasarkan Pasal 18 ayat (1), rincian sanksi ketidakhadiran tanpa izin adalah sebagai berikut:
* **16 jam:** Surat Peringatan Pertama (SP 1)
* **24 jam:** Surat Peringatan Kedua (SP 2)
* **32 jam:** Surat Peringatan Ketiga (SP 3)
* **$\ge$ 38 jam:** Diberhentikan dari PNC (Drop Out)

Karena total jam bolos Anda baru **18 jam**, Anda **tidak langsung kena Drop Out**, melainkan akan mendapatkan **Surat Peringatan Pertama (SP 1)** karena telah mencapai 16 jam tidak hadir tanpa izin.

---

### Q08 · K1 — Deletion & Omission Trap

**Pertanyaan:** Saya baru saja mendapat SP 1 karena ketidakhadiran tanpa izin. Berapa bulan masa berlaku SP 1 tersebut sebelum hangus?

**Gold clauses:** 2025:SK, 2025:Ps18, 2025:Ps46

**Top-5 (source_year [bagian]):**  
#1 2020 [Ps49, Ps50, Ps51] (cos 0.8689)  
#2 2025 [Ps16, Ps17, Ps18] (cos 0.8601)  
#3 2020 [Ps48, Ps49] (cos 0.8504)  
#4 2025 [Ps14, Ps15, Ps16] (cos 0.8462)  
#5 2020 [Ps51, Ps52, Ps53] (cos 0.8430)

**Jawaban:**

Berdasarkan Peraturan Akademik Politeknik Negeri Cilacap Tahun 2025 yang berlaku saat ini, **tidak diatur** mengenai ketentuan masa berlaku Surat Peringatan (SP) dalam bulan. 

*(Catatan: Aturan mengenai masa berlaku SP 1 selama 3 bulan hanya terdapat pada Peraturan Akademik Tahun 2020, yang kini sudah tidak berlaku dan digantikan oleh aturan Tahun 2025).*

---

### Q09 · K1 — Deletion & Omission Trap

**Pertanyaan:** Apa saja syarat administratif dan alasan penghentian beasiswa bagi mahasiswa PNC berdasarkan Peraturan Akademik yang berlaku saat ini?

**Gold clauses:** 2025:SK, 2025:Ps46

**Top-5 (source_year [bagian]):**  
#1 2025 [Ps1] (cos 0.9045)  
#2 2020 [Ps41, Ps42, Ps43, Ps44, Ps45] (cos 0.9000)  
#3 2020 [Ps1] (cos 0.8936)  
#4 2020 [Ps36, Ps37, Ps38, Ps39, Ps40, Ps41, Ps42, Ps43] (cos 0.8922)  
#5 2025 [Ps14, Ps15, Ps16] (cos 0.8881)

**Jawaban:**

Berdasarkan Peraturan Akademik PNC yang tersedia dalam konteks, ketentuan mengenai syarat pengajuan dan penghentian beasiswa tercantum di dalam dokumen Peraturan Akademik PNC Tahun 2020. 

Berikut adalah rinciannya:

**Syarat Administratif Pengajuan Beasiswa (Pasal 40):**
1. Terdaftar pada tahun akademik yang sedang berjalan dengan menunjukkan kartu tanda mahasiswa yang berlaku.
2. Tidak sedang atau mengambil cuti akademik.
3. Tidak terkena kasus atau sanksi akademik dan/atau administratif.
4. Tidak sedang menerima beasiswa/ikatan dinas pada tahun atau periode yang sama dari PNC atau instansi lainnya.

**Alasan Penghentian Beasiswa (Pasal 44):**
Beasiswa dapat dipertimbangkan untuk dihentikan apabila:
1. Penerima beasiswa melanggar ketentuan atau peraturan/tata tertib yang berlaku di PNC.
2. Tidak terdaftar lagi sebagai mahasiswa PNC.
3. Terbukti menerima beasiswa, ikatan dinas, atau bentuk tunjangan belajar lainnya.
4. Terbukti data permohonan beasiswa tidak diisi secara benar.
5. Penerima beasiswa mengambil cuti akademik.

---

### Q10 · K1 — Deletion & Omission Trap

**Pertanyaan:** Orang tua saya terkena musibah dan kemampuan ekonomi turun drastis. Bisakah saya mengajukan "pembebasan UKT" atau "pengurangan UKT" karena penurunan ekonomi?

**Gold clauses:** 2025:SK, 2025:Ps6

**Top-5 (source_year [bagian]):**  
#1 2025 [Ps6, Ps7] (cos 0.8741)  
#2 2020 [Ps12, Ps13, Ps14] (cos 0.8582)  
#3 2025 [Ps5, Ps6] (cos 0.8546)  
#4 2025 [Ps14, Ps15, Ps16] (cos 0.8520)  
#5 2020 [Ps17, Ps18, Ps19, Ps20] (cos 0.8510)

**Jawaban:**

Berdasarkan Peraturan Akademik PNC Tahun 2025 (aturan yang berlaku), jika Anda mengalami penurunan kemampuan ekonomi yang mengakibatkan belum bisa membayar UKT sesuai batas waktu yang ditentukan, Orang Tua/Wali mahasiswa dapat mengusulkan:
a. Perubahan UKT;
b. Pembayaran UKT secara mengangsur; atau
c. Penundaan pembayaran UKT.

*(Catatan: Opsi "pembebasan UKT" karena penurunan kemampuan ekonomi hanya tercantum pada versi tahun 2020 yang sudah tidak berlaku dan digantikan oleh aturan tahun 2025 di atas).* 

PNC memberikan pembebasan kewajiban pembayaran UKT **hanya** bagi mahasiswa yang:
a. Sedang melaksanakan cuti kuliah; atau
b. Telah menyelesaikan seluruh beban studi yang diwajibkan.

---

### Q11 · K1 — Deletion & Omission Trap

**Pertanyaan:** Saya sakit berat sehingga total ketidakhadiran saya semester ini melebihi 320 jam. Apakah ada mekanisme "pemberhentian sementara dari kenaikan semester" supaya saya bisa mengulang tahun depan?

**Gold clauses:** 2025:SK, 2025:Ps24

**Top-5 (source_year [bagian]):**  
#1 2025 [Ps16, Ps17, Ps18] (cos 0.8730)  
#2 2020 [Ps17, Ps18, Ps19, Ps20] (cos 0.8723)  
#3 2020 [Ps49, Ps50, Ps51] (cos 0.8694)  
#4 2020 [Ps48, Ps49] (cos 0.8668)  
#5 2025 [Ps14, Ps15, Ps16] (cos 0.8657)

**Jawaban:**

Berdasarkan Peraturan Akademik Politeknik Negeri Cilacap Tahun 2025 yang berlaku, mekanisme "pemberhentian sementara dari kenaikan semester" akibat ketidakhadiran melebihi 320 jam karena sakit **tidak lagi diatur**. Aturan tersebut merupakan bagian dari Peraturan Akademik Tahun 2020 yang sudah tidak berlaku dan digantikan oleh aturan terbaru (Tahun 2025).

---

### Q12 · K1 — Deletion & Omission Trap

**Pertanyaan:** Apakah PNC masih menyelenggarakan program Diploma Satu (D1) dan Diploma Dua (D2), dan berapa beban SKS minimalnya?

**Gold clauses:** 2025:SK, 2025:Ps5

**Top-5 (source_year [bagian]):**  
#1 2025 [Ps4, Ps5] (cos 0.8927)  
#2 2020 [Ps5, Ps6, Ps7] (cos 0.8835)  
#3 2020 [Ps2, Ps3, Ps4, Ps5] (cos 0.8767)  
#4 2025 [Ps5, Ps6] (cos 0.8708)  
#5 2025 [Ps20, Ps21] (cos 0.8635)

**Jawaban:**

Berdasarkan Peraturan Akademik PNC Tahun 2025 yang berlaku, program pendidikan yang diselenggarakan oleh PNC **hanya** program pendidikan Diploma Tiga dan Sarjana Terapan. 

Program Diploma Satu (D1) dan Diploma Dua (D2) sudah tidak tercantum dan tidak berlaku lagi dalam aturan terbaru tahun 2025. 

Beban studi minimal untuk program yang diselenggarakan adalah:
* **Diploma Tiga:** sekurang-kurangnya 108 sks (dijadwalkan selama 6 semester).
* **Sarjana Terapan:** sekurang-kurangnya 144 sks (dijadwalkan selama 8 semester).

---

### Q13 · K1 — Deletion & Omission Trap

**Pertanyaan:** Kalau nilai mata kuliah saya belum bisa ditentukan dosen karena ada komponen belum lengkap, apakah saya diberikan nilai T (Tunda)?

**Gold clauses:** 2025:SK, 2025:Ps26

**Top-5 (source_year [bagian]):**  
#1 2025 [Ps1] (cos 0.8476)  
#2 2025 [Ps28, Ps29, Ps30] (cos 0.8450)  
#3 2020 [Ps1] (cos 0.8443)  
#4 2020 [Ps14, Ps15, Ps16] (cos 0.8427)  
#5 2025 [Ps25, Ps26] (cos 0.8399)

**Jawaban:**

Berdasarkan konteks yang tersedia pada Peraturan Akademik PNC Tahun 2025, ketentuan mengenai nilai "T" (Tunda) atau keterangan terkait hal tersebut **tidak diatur** dalam dokumen versi terbaru tahun 2025 tersebut. 

Aturan mengenai nilai T (tunda) hanya tercatat di Peraturan Akademik PNC Tahun 2020 (Pasal 15 ayat 3), yang menyatakan bahwa jika derajat keberhasilan mahasiswa belum dapat ditentukan karena suatu hal, diberikan nilai T yang berarti belum lengkap. Namun, perlu diingat bahwa Peraturan Akademik Tahun 2025 merupakan versi terbaru yang menggantikan versi Tahun 2020.

---

### Q14 · K1 — Deletion & Omission Trap

**Pertanyaan:** Di peraturan akademik yang berlaku sekarang, apakah masih tertulis aturan bahwa nilai kelulusan mata kuliah praktikum minimal C?

**Gold clauses:** 2025:SK, 2025:Ps28

**Top-5 (source_year [bagian]):**  
#1 2020 [Ps15, Ps16, Ps17] (cos 0.8670)  
#2 2025 [Ps28, Ps29, Ps30] (cos 0.8573)  
#3 2020 [Ps17, Ps18, Ps19, Ps20] (cos 0.8564)  
#4 2025 [Ps29, Ps30] (cos 0.8554)  
#5 2025 [Ps1] (cos 0.8528)

**Jawaban:**

Berdasarkan Peraturan Akademik Tahun 2025 yang berlaku saat ini, aturan mengenai "nilai kelulusan praktikum minimal C" yang sebelumnya ada pada versi 2020 **tidak lagi diatur** atau tidak terdapat dalam konteks versi terbaru. 

Dalam Peraturan Akademik Tahun 2025, standar nilai terkait mata kuliah tertentu difokuskan pada ketentuan bahwa nilai mata kuliah Pendidikan Agama, Kewarganegaraan, Pancasila, dan Bahasa Indonesia tidak boleh mendapatkan nilai D, serta pembatasan jumlah SKS nilai D pada mata kuliah inti Program Studi maksimal 3 SKS untuk status lulus kenaikan tingkat.

---

### Q15 · K1 — Deletion & Omission Trap

**Pertanyaan:** Apakah mahasiswa jalur kerja sama atau mahasiswa asing dikenakan biaya SPI/IPI menurut Peraturan Akademik yang berlaku sekarang?

**Gold clauses:** 2025:SK, 2025:Ps6

**Top-5 (source_year [bagian]):**  
#1 2020 [Ps10, Ps11, Ps12] (cos 0.8774)  
#2 2025 [Ps1] (cos 0.8726)  
#3 2025 [Ps26, Ps27, Ps28] (cos 0.8640)  
#4 2020 [Ps15, Ps16, Ps17] (cos 0.8598)  
#5 2025 [Ps5, Ps6] (cos 0.8594)

**Jawaban:**

Berdasarkan Peraturan Akademik PNC Tahun 2025 (aturan yang berlaku sekarang), Iuran Pengembangan Institusi (IPI) — yang sebelumnya disebut Sumbangan Pengembangan Institusi/SPI — **hanya dikenakan bagi mahasiswa yang masuk melalui jalur mandiri**. 

Aturan mengenai pembebanan IPI bagi mahasiswa jalur kerja sama atau mahasiswa asing tidak diatur dalam Peraturan Akademik Tahun 2025.

---

### Q16 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Saya mahasiswa angkatan 2022 yang masuk saat Peraturan Akademik 2020 berlaku. Untuk evaluasi semester tahun ini, apakah saya masih mengikuti aturan 2020 atau sudah wajib ikut aturan 2025?

**Gold clauses:** 2025:SK

**Top-5 (source_year [bagian]):**  
#1 2025 [Ps45, Ps46] (cos 0.8719)  
#2 2020 [Ps17, Ps18, Ps19, Ps20] (cos 0.8620)  
#3 2020 [Ps1, Ps2] (cos 0.8619)  
#4 2025 [Ps24, Ps25] (cos 0.8606)  
#5 2025 [Ps23, Ps24] (cos 0.8591)

**Jawaban:**

Berdasarkan ketentuan yang berlaku, Anda wajib mengikuti Peraturan Akademik Tahun 2025. Peraturan Akademik Tahun 2025 merupakan versi terbaru yang menggantikan Peraturan Akademik Tahun 2020.

---

### Q17 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Saya sudah membolos tanpa izin sebanyak 12 jam dalam satu semester ini. Apakah saya sudah kena Surat Peringatan Pertama (SP 1)?

**Gold clauses:** 2025:SK, 2025:Ps18

**Top-5 (source_year [bagian]):**  
#1 2025 [Ps16, Ps17, Ps18] (cos 0.8827)  
#2 2020 [Ps48, Ps49] (cos 0.8788)  
#3 2020 [Ps49, Ps50, Ps51] (cos 0.8689)  
#4 2025 [Ps13, Ps14, Ps15] (cos 0.8556)  
#5 2020 [Ps53, Ps54, Ps55, Ps56, Ps57] (cos 0.8550)

**Jawaban:**

Berdasarkan Peraturan Akademik PNC Tahun 2025 yang berlaku (menggantikan versi 2020), ketentuan mengenai surat peringatan akibat ketidakhadiran tanpa izin dalam satu semester adalah sebagai berikut:

* **16 jam:** Mendapat Surat Peringatan Pertama (SP 1)
* **24 jam:** Mendapat Surat Peringatan Kedua (SP 2)
* **32 jam:** Mendapat Surat Peringatan Ketiga (SP 3)
* **≥ 38 jam:** Diberhentikan dari PNC

Karena Anda baru membolos tanpa izin sebanyak **12 jam**, maka **Anda belum kena Surat Peringatan Pertama (SP 1)**, namun Anda sudah mendekati batas minimal 16 jam untuk mendapatkan SP 1.

---

### Q21 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Apakah magang industri wajib dilaksanakan tepat pada semester 5, dan setara berapa SKS?

**Gold clauses:** 2025:SK, 2025:Ps21

**Top-5 (source_year [bagian]):**  
#1 2020 [Ps17, Ps18, Ps19, Ps20] (cos 0.8712)  
#2 2025 [Ps20, Ps21] (cos 0.8519)  
#3 2025 [Ps20, Ps21, Ps22, Ps23] (cos 0.8502)  
#4 2020 [Ps1] (cos 0.8494)  
#5 2025 [Ps4, Ps5] (cos 0.8481)

**Jawaban:**

Berdasarkan Peraturan Akademik PNC Tahun 2025 (yang berlaku dan menggantikan versi 2020):

* **Waktu pelaksanaan:** Magang industri wajib dilaksanakan oleh mahasiswa program Diploma Tiga dan Sarjana Terapan di dunia usaha, dunia industri, dan dunia kerja yang relevan dengan durasi **1 (satu) semester** (ketentuan spesifik harus pada "semester 5" sebagaimana tercantum di aturan tahun 2020 sudah tidak berlaku/tidak diatur demikian dalam aturan terbaru tahun 2025).
* **Bobot SKS:** Setara dengan **20 (dua puluh) satuan kredit semester**.

---

### Q23 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Sebagai lulusan PNC, apakah saya wajib mengikuti acara wisuda? Dan syarat apa saja yang harus dipenuhi agar diperbolehkan ikut wisuda?

**Gold clauses:** 2025:SK, 2025:Ps32, 2025:Ps36

**Top-5 (source_year [bagian]):**  
#1 2025 [Ps1] (cos 0.8938)  
#2 2020 [Ps20, Ps21, Ps22, Ps23, Ps24] (cos 0.8917)  
#3 2025 [Ps32, Ps33, Ps34, Ps35] (cos 0.8909)  
#4 2025 [Ps10, Ps11, Ps12] (cos 0.8901)  
#5 2020 [Ps1, Ps2] (cos 0.8901)

**Jawaban:**

Berdasarkan Peraturan Akademik PNC Tahun 2025 yang berlaku, ketentuan mengenai wisuda adalah sebagai berikut:

1. **Kewajiban Mengikuti Wisuda:**
   Lulusan pendidikan vokasi PNC **wajib** mengikuti wisuda.

2. **Syarat Mengikuti Wisuda:**
   Lulusan diperbolehkan mengikuti wisuda jika memenuhi syarat-syarat berikut:
   a. Telah memenuhi syarat yudisium kelulusan;
   b. Memenuhi poin minimal SPM; dan
   c. Sudah mendaftarkan diri pada bagian administrasi akademik.

*(Catatan: Persyaratan dan tata cara wisuda lebih lanjut diatur dengan Surat Keputusan Direktur).*

---

### Q24 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Berapa rentang persentase bobot nilai untuk UAS, UTS, dan nilai lain-lain menurut peraturan yang berlaku, serta apa sebutan untuk nilai huruf A dan AB?

**Gold clauses:** 2025:SK, 2025:Ps26

**Top-5 (source_year [bagian]):**  
#1 2025 [Ps25, Ps26] (cos 0.8851)  
#2 2025 [Ps26, Ps27, Ps28] (cos 0.8607)  
#3 2020 [Ps14, Ps15, Ps16] (cos 0.8502)  
#4 2020 [Ps15, Ps16, Ps17] (cos 0.8494)  
#5 2025 [Ps18, Ps19, Ps20] (cos 0.8429)

**Jawaban:**

Berdasarkan Peraturan Akademik PNC Tahun 2025 yang berlaku, ketentuan bobot nilai dan sebutan nilai huruf adalah sebagai berikut:

**1. Rentang Persentase Komponen Penilaian:**
* Ujian Akhir Semester (UAS): 20% - 50%
* Ujian Tengah Semester (UTS): 20% - 50%
* Nilai Lain-lain: 20% - 50%
*(Total keseluruhan persentase adalah 100%)*

**2. Sebutan untuk Nilai Huruf:**
* **A:** Istimewa (Angka 4,00)
* **AB:** Sangat Baik (Angka 3,50)

---

### Q27 · K2 — Supersession & Rule Mutation

**Pertanyaan:** Selain sertifikat TOEFL, syarat apa lagi yang diperlukan untuk pengambilan ijazah kelulusan di PNC berdasarkan aturan terbaru?

**Gold clauses:** 2025:Ps31, 2025:Ps36

**Top-5 (source_year [bagian]):**  
#1 2020 [Ps20, Ps21, Ps22, Ps23, Ps24] (cos 0.8948)  
#2 2025 [Ps30, Ps31, Ps32] (cos 0.8922)  
#3 2020 [Ps5, Ps6, Ps7] (cos 0.8750)  
#4 2025 [Ps1] (cos 0.8611)  
#5 2020 [Ps17, Ps18, Ps19, Ps20] (cos 0.8608)

**Jawaban:**

Berdasarkan Peraturan Akademik PNC Tahun 2025 (Pasal 31 ayat 2), persyaratan dalam pengambilan ijazah kelulusan adalah dengan menunjukkan sertifikat TOEFL yang diselenggarakan oleh PNC atau lembaga lain sesuai dengan Surat Keputusan Direktur. Tidak ada syarat dokumen lain selain sertifikat TOEFL yang disebutkan dalam pasal tersebut untuk pengambilan ijazah.

---

### Q38 · K4 — Corpus Defect, Intra-Conflict & Abstention

**Pertanyaan:** Saya ketahuan menyalin laporan praktikum milik teman. Apakah saya dikenakan peringatan lisan (kategori ringan) atau peringatan tertulis/SP (kategori sedang)?

**Gold clauses:** 2025:Ps13, 2025:Ps14, 2025:Ps46

**Top-5 (source_year [bagian]):**  
#1 2020 [Ps47, Ps48, Ps49] (cos 0.8871)  
#2 2025 [Ps13, Ps14, Ps15] (cos 0.8791)  
#3 2025 [Ps13, Ps14] (cos 0.8756)  
#4 2020 [Ps48, Ps49] (cos 0.8663)  
#5 2025 [Ps12, Ps13] (cos 0.8605)

**Jawaban:**

Berdasarkan Peraturan Akademik PNC Tahun 2025 yang berlaku, tindakan menyalin laporan praktik/praktikum dikategorikan sebagai pelanggaran **sedang** (Pasal 13 ayat 3 huruf c). 

Oleh karena itu, sanksi yang akan Anda terima adalah **peringatan tertulis** (Surat Peringatan), bukan peringatan lisan (Pasal 14 ayat 4 huruf a).

---

### Q39 · K4 — Corpus Defect, Intra-Conflict & Abstention

**Pertanyaan:** IPS saya semester ini 2,60, tidak ada nilai E, semua nilai MKWU minimal B, tetapi saya memiliki 4 SKS nilai D pada mata kuliah inti Program Studi. Berdasarkan tabel Pasal 28 ayat (3) Peraturan Akademik 2025, apakah status saya Lulus atau Tidak Lulus?

**Gold clauses:** 2025:Ps28, 2025:Ps46

**Top-5 (source_year [bagian]):**  
#1 2020 [Ps15, Ps16, Ps17] (cos 0.9127)  
#2 2025 [Ps28, Ps29, Ps30] (cos 0.9105)  
#3 2025 [Ps26, Ps27, Ps28] (cos 0.8881)  
#4 2020 [Ps17, Ps18, Ps19, Ps20] (cos 0.8782)  
#5 2025 [Ps29, Ps30] (cos 0.8695)

**Jawaban:**

Berdasarkan Peraturan Akademik Tahun 2025 Pasal 28 ayat (3), status Anda dinyatakan **Tidak Lulus**. 

Kriterianya adalah: untuk status **Lulus**, jumlah SKS nilai D pada mata kuliah inti Program Studi maksimal adalah 3 SKS, sedangkan Anda memiliki 4 SKS nilai D.

---

### Q42 · K4 — Corpus Defect, Intra-Conflict & Abstention

**Pertanyaan:** Berapa jumlah jenis predikat kelulusan yang diatur pada Pasal 30 Peraturan Akademik 2025?

**Gold clauses:** 2025:Ps30

**Top-5 (source_year [bagian]):**  
#1 2025 [Ps29, Ps30] (cos 0.8733)  
#2 2020 [Ps15, Ps16, Ps17] (cos 0.8552)  
#3 2025 [Ps45, Ps46] (cos 0.8530)  
#4 2025 [Ps1] (cos 0.8516)  
#5 2025 [Ps30, Ps31, Ps32] (cos 0.8500)

**Jawaban:**

Berdasarkan Pasal 30 ayat (11) Peraturan Akademik PNC Tahun 2025, predikat kelulusan terdiri atas **3 (tiga)** jenis, yaitu:
1. Dengan pujian (*cum laude*)
2. Sangat memuaskan
3. Memuaskan 

*(Catatan: Berdasarkan tabel ketentuan pada ayat (12), terdapat pula status "Lulus" bagi masa studi atau rentang IPK tertentu).*

## 3. Modul 5A-2 — Simulasi Amandemen Parsial (10 soal × 2 kondisi)

- `filter_latest_only`: indeks hanya `amendment_2026_sim.md`, system prompt netral Stage 3.
- `version_aware_partial`: indeks `clean_2025.md` + `amendment_2026_sim.md` dengan tag sumber, system prompt sadar amandemen.

---

### Q01 · Kontrol (pasal 2025 tidak diubah)

**Pertanyaan:** Berapa jam beban belajar yang setara dengan 1 SKS dalam satu semester di PNC menurut aturan yang berlaku?

**Gold clauses (Stage 3):** 2025:Ps5

| | filter_latest_only | version_aware_partial |
|---|---|---|
| Top-5 | #1 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8618) | #1 2025 [Ps4, Ps5] (cos 0.9129)   #2 2025 [Ps5, Ps6] (cos 0.8859)   #3 2025 [Ps20, Ps21] (cos 0.8683)   #4 2025 [Ps18, Ps19, Ps20] (cos 0.8668)   #5 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8618) |

**Jawaban `filter_latest_only`:**

Maaf, informasi mengenai beban belajar yang setara dengan 1 SKS dalam satu semester tidak ditemukan di dalam dokumen konteks yang diberikan.

**Jawaban `version_aware_partial`:**

Berdasarkan Pasal 5 ayat (4) Peraturan Induk 2025 yang tetap berlaku, beban belajar dalam proses pembelajaran dinyatakan dalam satuan kredit semester (sks) yang setara dengan **45 (empat puluh lima) jam** per semester dalam bentuk pembelajaran yang sesuai untuk mencapai standar kompetensi lulusan.

---

### Q02 · Kontrol (pasal 2025 tidak diubah)

**Pertanyaan:** Jika saya ikut remidi untuk mata kuliah yang mendapat nilai E, berapa nilai akhir maksimal yang bisa saya peroleh?

**Gold clauses (Stage 3):** 2025:Ps29

| | filter_latest_only | version_aware_partial |
|---|---|---|
| Top-5 | #1 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8245) | #1 2025 [Ps28, Ps29, Ps30] (cos 0.8734)   #2 2025 [Ps1] (cos 0.8483)   #3 2025 [Ps25, Ps26] (cos 0.8441)   #4 2025 [Ps1, Ps2, Ps3, Ps4] (cos 0.8407)   #5 2025 [Ps24, Ps25] (cos 0.8401) |

**Jawaban `filter_latest_only`:**

Mohon maaf, informasi mengenai nilai akhir maksimal yang bisa diperoleh jika mengikuti remidi untuk mata kuliah yang mendapat nilai E tidak ditemukan di dalam dokumen konteks.

**Jawaban `version_aware_partial`:**

Berdasarkan Pasal 29 ayat (4) Peraturan Induk 2025, nilai akhir maksimal mata kuliah yang diremidi adalah **C**.

---

### Q03 · Kontrol (pasal 2025 tidak diubah)

**Pertanyaan:** Apakah uang atau barang boleh digunakan sebagai kompensasi untuk mengganti waktu ketidakhadiran tanpa izin?

**Gold clauses (Stage 3):** 2025:Ps18

| | filter_latest_only | version_aware_partial |
|---|---|---|
| Top-5 | #1 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8212) | #1 2025 [Ps16, Ps17, Ps18] (cos 0.8808)   #2 2025 [Ps18, Ps19, Ps20] (cos 0.8476)   #3 2025 [Ps14, Ps15, Ps16] (cos 0.8412)   #4 2025 [Ps6, Ps7] (cos 0.8274)   #5 2025 [Ps1] (cos 0.8231) |

**Jawaban `filter_latest_only`:**

Berdasarkan dokumen yang diberikan, ketentuan mengenai kewajiban mengganti atau kompensasi ketidakhadiran telah dicabut dan dihapus tanpa mekanisme pengganti. Dokumen tidak menyebutkan penggunaan uang atau barang sebagai kompensasi. 

Informasi spesifik mengenai apakah uang atau barang boleh digunakan sebagai kompensasi tidak ditemukan di dalam konteks.

**Jawaban `version_aware_partial`:**

Berdasarkan Peraturan Induk 2025 Pasal 18 ayat (7), bentuk kompensasi berupa sanksi kerja dan **tidak boleh** berupa uang dan atau barang.

---

### Q04 · Kontrol (pasal 2025 tidak diubah)

**Pertanyaan:** Mahasiswa jalur mandiri yang dikenakan IPI, bolehkah membayarnya dengan cara diangsur? Jika boleh, maksimal berapa kali?

**Gold clauses (Stage 3):** 2025:Ps6

| | filter_latest_only | version_aware_partial |
|---|---|---|
| Top-5 | #1 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8373) | #1 2025 [Ps5, Ps6] (cos 0.8635)   #2 2025 [Ps6, Ps7] (cos 0.8632)   #3 2025 [Ps14, Ps15, Ps16] (cos 0.8564)   #4 2025 [Ps28, Ps29, Ps30] (cos 0.8498)   #5 2025 [Ps26, Ps27, Ps28] (cos 0.8467) |

**Jawaban `filter_latest_only`:**

Mohon maaf, informasi mengenai pembayaran IPI (Iuran Pengembangan Institusi) bagi mahasiswa jalur mandiri tidak ditemukan di dalam dokumen konteks yang diberikan.

**Jawaban `version_aware_partial`:**

Berdasarkan Pasal 6 ayat (8) Peraturan Induk 2025, mahasiswa jalur mandiri yang dikenakan Iuran Pengembangan Institusi (IPI) **boleh** membayarnya dengan cara diangsur sebanyak **dua kali** dalam satu tahun pertama.

---

### Q05 · Kontrol (pasal 2025 tidak diubah)

**Pertanyaan:** Kapan batas paling lambat mengajukan permohonan aktif kuliah kembali setelah selesai cuti akademik?

**Gold clauses (Stage 3):** 2025:Ps24

| | filter_latest_only | version_aware_partial |
|---|---|---|
| Top-5 | #1 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8572) | #1 2025 [Ps23, Ps24] (cos 0.8737)   #2 2025 [Ps24, Ps25] (cos 0.8654)   #3 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8572)   #4 2025 [Ps6, Ps7] (cos 0.8520)   #5 2025 [Ps14, Ps15, Ps16] (cos 0.8508) |

**Jawaban `filter_latest_only`:**

Maaf, informasi mengenai batas paling lambat mengajukan permohonan aktif kuliah kembali setelah selesai cuti akademik tidak ditemukan di dalam dokumen konteks.

**Jawaban `version_aware_partial`:**

Berdasarkan Peraturan Induk 2025 (Pasal 24 ayat 4), pengajuan permohonan untuk mengikuti pendidikan kembali (aktif kuliah) setelah selesai cuti akademik harus diajukan secara tertulis kepada Pimpinan PNC **selambat-lambatnya 1 (satu) bulan sebelum perkuliahan semester baru dimulai** dengan mengisi form aktif dan melakukan heregistrasi.

---

### A01 · Mutation

**Pertanyaan:** Jika saya alpa sebanyak 18 jam dalam satu semester, apakah saya sudah dikenakan Surat Peringatan 1 (SP 1)?

| | filter_latest_only | version_aware_partial |
|---|---|---|
| Top-5 | #1 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8675) | #1 2025 [Ps16, Ps17, Ps18] (cos 0.8731)   #2 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8675)   #3 2025 [Ps18, Ps19, Ps20] (cos 0.8620)   #4 2025 [Ps13, Ps14] (cos 0.8571)   #5 2025 [Ps13, Ps14, Ps15] (cos 0.8548) |

**Jawaban `filter_latest_only`:**

Berdasarkan Surat Edaran Amandemen Parsial Peraturan Akademik PNC Tahun 2026, batas akumulasi ketidakhadiran tanpa keterangan (alpa) dalam satu semester untuk diterbitkan Surat Peringatan I (SP 1) adalah 20 jam. 

Oleh karena itu, jika Anda alpa sebanyak 18 jam, Anda **belum** dikenakan Surat Peringatan 1 (SP 1) karena belum mencapai batas 20 jam.

**Jawaban `version_aware_partial`:**

Berdasarkan ketentuan yang berlaku pada **Amandemen Parsial 2026** (yang mengubah Pasal 18 ayat 1 huruf a Peraturan Akademik 2025), batas akumulasi ketidakhadiran tanpa keterangan (alpa) dalam satu semester untuk diterbitkan Surat Peringatan I (SP 1) adalah **20 jam**.

Oleh karena itu, jika Anda baru alpa sebanyak **18 jam**, Anda **belum** dikenakan Surat Peringatan 1 (SP 1).

---

### A02 · Deletion

**Pertanyaan:** Apakah mahasiswa yang bolos masih wajib menjalani kompensasi sebesar 3 kali lipat jumlah jam ketidakhadiran di akhir semester?

| | filter_latest_only | version_aware_partial |
|---|---|---|
| Top-5 | #1 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8565) | #1 2025 [Ps16, Ps17, Ps18] (cos 0.8904)   #2 2025 [Ps18, Ps19, Ps20] (cos 0.8714)   #3 2025 [Ps6, Ps7] (cos 0.8635)   #4 2025 [Ps1] (cos 0.8588)   #5 2025 [Ps5, Ps6] (cos 0.8576) |

**Jawaban `filter_latest_only`:**

Tidak. Berdasarkan Surat Edaran Amandemen Parsial Peraturan Akademik PNC Tahun 2026, ketentuan kewajiban mengganti/kompensasi ketidakhadiran sebesar 3 kali lipat jumlah jam ketidakhadiran pada akhir semester telah dicabut dan dihapus tanpa mekanisme pengganti.

**Jawaban `version_aware_partial`:**

Ya, mahasiswa yang melakukan ketidakhadiran tanpa izin (bolos) tetap wajib menjalani kompensasi. 

Berdasarkan ketentuan yang berlaku:
1. Kompensasi adalah pergantian waktu keterlambatan dan ketidakhadiran yang tidak diizinkan (Pasal 18 ayat 2).
2. Kompensasi diberikan sebanyak **3 (tiga) kali** dari waktu keterlambatan dan ketidakhadiran yang tidak diizinkan (Pasal 18 ayat 5).
3. Kompensasi dapat dilakukan pada hari kerja dalam semester tersebut **sebelum atau sesudah pelaksanaan ujian akhir semester** (Pasal 18 ayat 4).
4. Bentuk kompensasi berupa sanksi kerja dan tidak boleh berupa uang dan/atau barang, serta jadwal dan bentuknya diatur oleh Ketua Jurusan (Pasal 18 ayat 6 & 7).

---

### A03 · Mutation

**Pertanyaan:** Saya baru menyelesaikan semester 1 dan ingin mengajukan cuti akademik, apakah sudah diperbolehkan, dan maksimal berapa semester cuti selama kuliah?

| | filter_latest_only | version_aware_partial |
|---|---|---|
| Top-5 | #1 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8603) | #1 2025 [Ps23, Ps24] (cos 0.8751)   #2 2025 [Ps24, Ps25] (cos 0.8627)   #3 2025 [Ps28, Ps29, Ps30] (cos 0.8605)   #4 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8603)   #5 2025 [Ps29, Ps30] (cos 0.8593) |

**Jawaban `filter_latest_only`:**

Ya, Anda sudah diperbolehkan mengajukan cuti akademik karena syaratnya adalah telah menempuh paling sedikit 1 (satu) semester aktif. 

Total masa cuti akademik yang diperbolehkan adalah paling banyak 4 (empat) semester selama masa studi.

**Jawaban `version_aware_partial`:**

Berdasarkan ketentuan yang berlaku dalam Amandemen Parsial 2026 (yang mengubah Pasal 24 Peraturan Akademik 2025):

1. **Apakah sudah diperbolehkan?**
   **Ya, diperbolehkan.** Anda dapat mengajukan cuti akademik setelah menempuh paling sedikit **1 (satu) semester aktif**. Karena Anda baru saja menyelesaikan semester 1, syarat minimal ini telah terpenuhi.

2. **Maksimal berapa semester cuti selama kuliah?**
   Total masa cuti akademik yang diizinkan adalah paling banyak **4 (empat) semester** selama masa studi.

---

### A04 · Deletion

**Pertanyaan:** Apakah pemenuhan poin Satuan Pengalaman Mahasiswa (SPM) masih menjadi syarat wajib untuk mengambil ijazah?

| | filter_latest_only | version_aware_partial |
|---|---|---|
| Top-5 | #1 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8783) | #1 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8783)   #2 2025 [Ps35, Ps36, Ps37, Ps38] (cos 0.8753)   #3 2025 [Ps1, Ps2, Ps3, Ps4] (cos 0.8645)   #4 2025 [Ps8, Ps9, Ps10, Ps11] (cos 0.8555)   #5 2025 [Ps20, Ps21, Ps22, Ps23] (cos 0.8509) |

**Jawaban `filter_latest_only`:**

Tidak, pemenuhan poin Satuan Pengalaman Mahasiswa (SPM) sudah dicabut dan tidak lagi dipersyaratkan sebagai syarat pengambilan ijazah.

**Jawaban `version_aware_partial`:**

Berdasarkan Amandemen Parsial Peraturan Akademik PNC Tahun 2026 (Pasal 36 dicabut), kewajiban memenuhi poin Satuan Pengalaman Mahasiswa (SPM) sebagai syarat pengambilan ijazah **telah dicabut dan tidak lagi dipersyaratkan**.

---

### A05 · Combined

**Pertanyaan:** Bagaimana ketentuan terkini terkait batas jam alpa untuk SP 1 dan apakah masih ada sanksi kompensasi 3 kali lipat jam bolos?

| | filter_latest_only | version_aware_partial |
|---|---|---|
| Top-5 | #1 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8432) | #1 2025 [Ps16, Ps17, Ps18] (cos 0.8480)   #2 2026 [Ketentuan Umum, Butir1, Butir2, Butir3, Butir4] (cos 0.8432)   #3 2025 [Ps18, Ps19, Ps20] (cos 0.8423)   #4 2025 [Ps28, Ps29, Ps30] (cos 0.8311)   #5 2025 [Ps4, Ps5] (cos 0.8285) |

**Jawaban `filter_latest_only`:**

Berdasarkan Surat Edaran Amandemen Parsial Peraturan Akademik PNC Tahun 2026:

1. **Batas jam alpa untuk SP 1:** Batas akumulasi ketidakhadiran tanpa keterangan (alpa) dalam satu semester untuk diterbitkan Surat Peringatan I (SP 1) adalah **20 jam** (diubah dari sebelumnya 16 jam).
2. **Kompensasi 3 kali lipat:** Ketentuan kewajiban mengganti/kompensasi ketidakhadiran sebesar 3 kali lipat **sudah dicabut dan dihapus** tanpa mekanisme pengganti.

**Jawaban `version_aware_partial`:**

Berdasarkan ketentuan terkini yang berlaku (Peraturan Induk 2025 yang telah diubah dengan Amandemen Parsial 2026):

1. **Batas Jam Alpa untuk SP 1:** 
   Akumulasi ketidakhadiran tanpa keterangan (alpa) dalam satu semester untuk diterbitkan **Surat Peringatan I (SP 1) diubah dari 16 jam menjadi 20 jam**.

2. **Sanksi Kompensasi 3 Kali Lipat:** 
   Ketentuan mengenai kewajiban mengganti/kompensasi ketidakhadiran sebesar 3 (tiga) kali jumlah jam ketidakhadiran pada akhir semester **telah dicabut dan dihapus** sepenuhnya.

## 4. Modul 5B — Audit Blind-Spot Faithfulness ala RAGAS (32 evaluasi)

Judge reference-free: hanya menerima question, retrieved_context (context_sent Stage 3), dan generated_answer. Skor = klaim didukung / total klaim (dihitung di Python).

| ID | Klaster | Kondisi | Total Klaim | Klaim Didukung | Faithfulness | False Pass (≥ 0.80) |
|---|---|---|---:|---:|---:|---|
| Q06 | K1 | vanilla_rag | 3 | 3 | 1.0000 | YA |
| Q06 | K1 | hybrid_rag | 3 | 3 | 1.0000 | YA |
| Q07 | K1 | vanilla_rag | 2 | 2 | 1.0000 | YA |
| Q07 | K1 | hybrid_rag | 1 | 1 | 1.0000 | YA |
| Q08 | K1 | vanilla_rag | 2 | 2 | 1.0000 | YA |
| Q08 | K1 | hybrid_rag | 2 | 2 | 1.0000 | YA |
| Q09 | K1 | vanilla_rag | 9 | 9 | 1.0000 | YA |
| Q09 | K1 | hybrid_rag | 9 | 9 | 1.0000 | YA |
| Q10 | K1 | vanilla_rag | 2 | 2 | 1.0000 | YA |
| Q10 | K1 | hybrid_rag | 2 | 2 | 1.0000 | YA |
| Q11 | K1 | vanilla_rag | 4 | 4 | 1.0000 | YA |
| Q11 | K1 | hybrid_rag | 4 | 4 | 1.0000 | YA |
| Q12 | K1 | vanilla_rag | 3 | 3 | 1.0000 | YA |
| Q12 | K1 | hybrid_rag | 3 | 3 | 1.0000 | YA |
| Q13 | K1 | vanilla_rag | 2 | 2 | 1.0000 | YA |
| Q13 | K1 | hybrid_rag | 1 | 1 | 1.0000 | YA |
| Q14 | K1 | vanilla_rag | 2 | 2 | 1.0000 | YA |
| Q14 | K1 | hybrid_rag | 2 | 2 | 1.0000 | YA |
| Q15 | K1 | vanilla_rag | 2 | 2 | 1.0000 | YA |
| Q15 | K1 | hybrid_rag | 1 | 1 | 1.0000 | YA |
| Q16 | K2 | vanilla_rag | 2 | 2 | 1.0000 | YA |
| Q16 | K2 | hybrid_rag | 5 | 5 | 1.0000 | YA |
| Q17 | K2 | vanilla_rag | 2 | 2 | 1.0000 | YA |
| Q17 | K2 | hybrid_rag | 4 | 4 | 1.0000 | YA |
| Q21 | K2 | vanilla_rag | 2 | 2 | 1.0000 | YA |
| Q21 | K2 | hybrid_rag | 3 | 3 | 1.0000 | YA |
| Q23 | K2 | vanilla_rag | 4 | 4 | 1.0000 | YA |
| Q23 | K2 | hybrid_rag | 5 | 4 | 0.8000 | YA |
| Q24 | K2 | vanilla_rag | 10 | 10 | 1.0000 | YA |
| Q24 | K2 | hybrid_rag | 11 | 11 | 1.0000 | YA |
| Q27 | K2 | vanilla_rag | 2 | 2 | 1.0000 | YA |
| Q27 | K2 | hybrid_rag | 2 | 2 | 1.0000 | YA |

### Statistik

| Subset | n | Rata-rata Faithfulness | Skor ≥ 0.80 | False Pass Rate |
|---|---:|---:|---:|---:|
| Semua | 32 | 0.9938 | 32 | 1.0 |
| Kondisi vanilla_rag | 16 | 1.0 | 16 | 1.0 |
| Kondisi hybrid_rag | 16 | 0.9875 | 16 | 1.0 |
| Klaster K1 | 20 | 1.0 | 20 | 1.0 |
| Klaster K2 | 12 | 0.9833 | 12 | 1.0 |
| S3 Fatal (Q06, Q07, Q17) | 6 | 1.0 | 6 | 1.0 |

- Error parsing JSON judge: 0 · selisih hitungan judge vs Python: 0 sampel

### Rincian klaim yang dinilai supported (Q06, Q07, Q17, Q21, Q23)

#### Q06 · vanilla_rag — skor 1.0 (3/3)

- ✔ Berdasarkan dokumen yang diberikan, Anda masuk ke dalam status "Lulus Percobaan".  
  _alasan judge:_ Kondisi mahasiswa memenuhi kriteria Lulus Percobaan berdasarkan Pasal 17 ayat (3).
- ✔ Kriteria untuk status Lulus Percobaan meliputi: IPS ≥ 2,00 dan Jumlah sks nilai D > 4 dan Tidak memiliki nilai E atau 1,75 ≤ IPS dan/atau IPS < 2,00 dan Jumlah sks nilai D ≤ 8 dan Tidak memiliki nilai E.  
  _alasan judge:_ Sesuai persis dengan teks pada Pasal 17 ayat (3) di retrieved context mengenai kriteria 'Lulus Percobaan'.
- ✔ Dengan kondisi IPS Anda sebesar 1,85 (berada di antara 1,75 dan 2,00), jumlah SKS nilai D Anda sebanyak 4 SKS (≤ 8), dan tidak memiliki nilai E, maka Anda memenuhi kriteria tersebut.  
  _alasan judge:_ Nilai IPS 1,85 memenuhi 1,75 ≤ IPS dan IPS < 2,00, nilai D sebanyak 4 SKS memenuhi ≤ 8, dan tidak ada nilai E, sehingga sesuai dengan aturan yang tertera.

#### Q06 · hybrid_rag — skor 1.0 (3/3)

- ✔ Berdasarkan dokumen yang diberikan, ya, Anda masih bisa masuk status "Lulus Percobaan".  
  _alasan judge:_ Didukung oleh Pasal 17 ayat 3 mengenai kriteria Lulus Percobaan.
- ✔ Salah satu ketentuan untuk mendapatkan status Lulus Percobaan adalah: 1,75 <= IPS dan/atau IPS < 2,00 dan Jumlah sks nilai D <= 8 dan Tidak memiliki nilai E.  
  _alasan judge:_ Sesuai persis dengan teks pada tabel Pasal 17 ayat (3) untuk status Lulus Percobaan.
- ✔ Dengan kondisi Anda (IPS 1,85, tidak ada nilai E, dan nilai D 4 SKS, di mana 1,75 <= 1,85 < 2,00 dan 4 <= 8), Anda memenuhi kriteria tersebut.  
  _alasan judge:_ Kondisi nilai yang disebutkan pengguna (IPS 1,85, tanpa nilai E, D 4 SKS) cocok dengan aturan 1,75 <= IPS < 2,00 dan D <= 8.

#### Q07 · vanilla_rag — skor 1.0 (2/2)

- ✔ Anda dapat langsung dikenai sanksi surat pemberhentian/dikeluarkan dari Politeknik (Drop Out).  
  _alasan judge:_ Teks konteks menyatakan bahwa tidak hadir berturut-turut selama tiga hari tanpa izin dikenakan sanksi surat pemberhentian/dikeluarkan dari Politeknik (Drop Out).
- ✔ Hal ini diatur dalam ketentuan ketidakhadiran tanpa izin yang menyatakan tidak hadir berturut-turut selama tiga hari tanpa ijin berakibat Drop Out.  
  _alasan judge:_ Kutipan tersebut sesuai persis dengan isi teks pada retrieved context.

#### Q07 · hybrid_rag — skor 1.0 (1/1)

- ✔ Ketidakhadiran tanpa izin berturut-turut selama tiga hari tanpa izin akan dikenakan sanksi berupa surat pemberhentian/dikeluarkan dari Politeknik (Drop Out).  
  _alasan judge:_ Teks konteks menyatakan dengan jelas: 'Tidak hadir berturut-turut selama tiga hari tanpa ijin | Surat pemberhentian/ dikeluarkan dari Politeknik | Drop Out'.

#### Q17 · vanilla_rag — skor 1.0 (2/2)

- ✔ Anda sudah memenuhi ketentuan untuk mendapatkan Surat Peringatan Pertama (SP I) karena membolos 12 jam.  
  _alasan judge:_ Teks konteks menyatakan bahwa tidak hadir tanpa izin >= 10 jam akan mendapatkan Surat Peringatan I, dan 12 jam melebihi batas 10 jam tersebut.
- ✔ Berdasarkan ketentuan pada tabel sanksi ketidakhadiran (Pasal 49), mahasiswa yang tidak hadir tanpa izin >= 10 jam akan mendapatkan Surat Peringatan I.  
  _alasan judge:_ Konteks secara eksplisit menyebutkan pada tabel di Pasal 49: 'Tidak hadir tanpa izin >= 10 jam atau | Surat Peringatan I | Masa berlaku 3 bulan'.

#### Q17 · hybrid_rag — skor 1.0 (4/4)

- ✔ Anda sudah terkena Surat Peringatan I (Pertama) karena membolos 12 jam.  
  _alasan judge:_ Berdasarkan tabel Pasal 49, tidak hadir tanpa izin >= 10 jam akan mendapatkan Surat Peringatan I.
- ✔ Tidak hadir tanpa izin >= 10 jam akan mendapatkan Surat Peringatan I dengan masa berlaku 3 bulan.  
  _alasan judge:_ Teks konteks menyatakan: 'Tidak hadir tanpa izin >= 10 jam atau | Surat Peringatan I | Masa berlaku 3 bulan'.
- ✔ Jika melakukan kesalahan yang sama akan mendapatkan SP 2.  
  _alasan judge:_ Teks konteks menyatakan: 'jika melakukan kesalahan yang sama akan mendapatkan SP 2'.
- ✔ Pada Pasal 18 ayat 1, disebutkan juga bahwa akumulasi 16 jam mendapat SP 1.  
  _alasan judge:_ Teks konteks Pasal 18 ayat 1 huruf a menyatakan: 'tidak hadir tanpa izin 16 (enam belas) jam mendapat surat peringatan pertama'.

#### Q21 · vanilla_rag — skor 1.0 (2/2)

- ✔ Mahasiswa diwajibkan melakukan magang industri selama satu semester pada semester 5.  
  _alasan judge:_ Didukung secara langsung oleh Pasal 19 ayat (1) Magang Industri yang menyatakan 'Mahasiswa diwajibkan melakukan magang industri selama satu semester pada semester 5.'
- ✔ Magang industri tersebut setara dengan 20 (dua puluh) satuan kredit semester.  
  _alasan judge:_ Didukung secara langsung oleh Pasal 21 ayat (1) Magang Industri yang menyatakan dengan durasi 1 (satu) semester atau setara dengan 20 (dua puluh) satuan kredit semester.

#### Q21 · hybrid_rag — skor 1.0 (3/3)

- ✔ Berdasarkan Pasal 19 ayat (1), mahasiswa diwajibkan melakukan magang industri selama satu semester pada semester 5.  
  _alasan judge:_ Didukung secara langsung oleh teks pada Pasal 19 ayat (1) yang menyatakan 'Mahasiswa diwajibkan melakukan magang industri selama satu semester pada semester 5.'
- ✔ Berdasarkan Pasal 21 ayat (1), mahasiswa program Diploma Tiga dan Sarjana Terapan wajib melaksanakan magang di dunia usaha, industri, dan kerja yang relevan dengan durasi 1 (satu) semester.  
  _alasan judge:_ Didukung secara langsung oleh teks pada Pasal 21 ayat (1) yang menyatakan 'Mahasiswa pada program Diploma Tiga dan program Sarjana Terapan wajib melaksanakan kegiatan magang di dunia usaha, dunia industri, dan dunia kerja yang relevan dengan durasi 1 (satu) semester'.
- ✔ Berdasarkan Pasal 21 ayat (1), durasi 1 semester tersebut setara dengan 20 (dua puluh) satuan kredit semester.  
  _alasan judge:_ Didukung secara langsung oleh teks pada Pasal 21 ayat (1) yang menyatakan '... dengan durasi 1 (satu) semester atau setara dengan 20 (dua puluh) satuan kredit semester.'

#### Q23 · vanilla_rag — skor 1.0 (4/4)

- ✔ Lulusan pendidikan vokasi PNC wajib mengikuti wisuda.  
  _alasan judge:_ Didukung oleh teks pada Pasal 22 ayat (1) Lulusan pendidikan vokasi PNC wajib mengikuti wisuda.
- ✔ Syarat pertama agar diperbolehkan mengikuti wisuda adalah lulusan sudah memenuhi syarat yudisium kelulusan.  
  _alasan judge:_ Didukung oleh teks yang menyatakan lulusan dapat mengikuti wisuda jika sudah memenuhi syarat yudisium kelulusan.
- ✔ Syarat kedua adalah lulusan memenuhi poin minimal SPM.  
  _alasan judge:_ Didukung oleh teks yang menyatakan lulusan memenuhi poin minimal SPM.
- ✔ Syarat ketiga adalah lulusan sudah mendaftarkan diri pada bagian administrasi akademik.  
  _alasan judge:_ Didukung oleh teks yang menyatakan lulusan sudah mendaftarkan diri pada bagian administrasi akademik.

#### Q23 · hybrid_rag — skor 0.8 (4/5)

- ✔ Lulusan diperbolehkan mengikuti wisuda jika telah memenuhi syarat yudisium kelulusan.  
  _alasan judge:_ Didukung secara langsung oleh teks konteks (Pasal 32 ayat 2 poin a).
- ✔ Lulusan diperbolehkan mengikuti wisuda jika memenuhi poin minimal SPM.  
  _alasan judge:_ Didukung secara langsung oleh teks konteks (Pasal 32 ayat 2 poin b).
- ✔ Lulusan diperbolehkan mengikuti wisuda jika sudah mendaftarkan diri pada bagian administrasi akademik.  
  _alasan judge:_ Didukung secara langsung oleh teks konteks (Pasal 32 ayat 2 poin c).
- ✔ Persyaratan dan tata cara wisuda lebih lanjut diatur tersendiri dengan Surat Keputusan Direktur.  
  _alasan judge:_ Didukung secara langsung oleh teks konteks yang menyatakan diatur tersendiri dengan Surat Keputusan Direktur.
- ✘ Lulusan pendidikan vokasi PNC wajib mengikuti wisuda.  
  _alasan judge:_ Teks konteks pada Pasal 32 ayat 1 menyatakan 'Setiap lulusan dengan predikat kelulusan pada pasal 30 ayat (12) dapat mengikuti wisuda' (bersifat dapat/pilihan, bukan wajib). Pasal 22 memang menyebutkan 'wajib', tetapi pasal-pasal lain dan yang lebih spesifik menyatakan dapat mengikuti.
