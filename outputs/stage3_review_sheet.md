# Tahap 3 — Review Sheet (Evaluasi Blind)

- Waktu eksekusi: 2026-12-23T14:20:56 · Mode: full
- Embedding: `intfloat/multilingual-e5-small` · LLM: `gemini-3.5-flash-lite` (versi dilaporkan API: gemini-3.5-flash-lite) · temperature=0.0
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

Berdasarkan dokumen yang diberikan, beban belajar 1 (satu) sks dalam satu semester setara dengan **45 (empat puluh lima)** jam dalam bentuk pembelajaran yang sesuai untuk mencapai standar kompetensi lulusan. 

Secara lebih rinci untuk setiap jenis mata kuliah:
* **Mata kuliah teori (1 sks):** Setara dengan **2,8 jam** (dengan rincian jumlah jam belajar terbimbing wajib per sks minimal 50 menit, dan sisa jam dapat diisi dengan penugasan terstruktur dan/atau mandiri).
* **Mata kuliah praktek/praktikum (1 sks):** Setara dengan **2,8 jam** (dengan rincian jumlah jam belajar terbimbing per sks minimal 100 menit, dan sisa jam dapat diisi dengan belajar terbimbing, penugasan terstruktur dan/atau mandiri).

### Jawaban Hybrid RAG

Berdasarkan dokumen yang berlaku, beban belajar 1 (satu) sks dalam satu semester setara dengan **45 (empat puluh lima)** jam dalam bentuk pembelajaran yang sesuai untuk mencapai standar kompetensi lulusan.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, beban belajar dalam proses pembelajaran untuk 1 (satu) sks setara dengan 45 (empat puluh lima) jam per semester.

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

Berdasarkan dokumen yang diberikan, nilai akhir maksimal mata kuliah yang diremidi adalah **C** (sebagaimana tercantum pada Pasal 29 ayat 4).

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, nilai akhir maksimal mata kuliah yang diremidi adalah **C**.

### Jawaban Oracle Context

Berdasarkan dokumen, nilai akhir maksimal mata kuliah yang diremidi adalah C.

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

Berdasarkan dokumen yang diberikan, uang dan/atau barang **tidak boleh** digunakan sebagai bentuk kompensasi. Bentuk kompensasi berupa sanksi kerja.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, **tidak boleh**. 

Bentuk kompensasi ditegaskan berupa sanksi kerja dan **tidak boleh berupa uang dan atau barang**.

### Jawaban Oracle Context

Tidak boleh. Berdasarkan dokumen, bentuk kompensasi berupa sanksi kerja dan tidak boleh berupa uang dan/atau barang.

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

Ya, boleh. Pembayaran IPI bagi mahasiswa jalur mandiri dapat diangsur sebanyak **dua kali** dalam satu tahun pertama.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, mahasiswa jalur mandiri yang dikenakan IPI **boleh** membayarnya dengan cara diangsur sebanyak **dua kali** dalam satu tahun pertama.

### Jawaban Oracle Context

Boleh. Pembayaran IPI dapat diangsur sebanyak dua kali dalam satu tahun pertama.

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

Berdasarkan dokumen yang diberikan, permohonan untuk mengikuti pendidikan kembali (aktif kuliah) harus diajukan secara tertulis kepada Pimpinan PNC selambat-lambatnya **1 (satu) bulan sebelum perkuliahan semester baru dimulai** dengan mengisi form aktif dan melakukan heregistrasi.

### Jawaban Hybrid RAG

Berdasarkan dokumen, permohonan untuk mengikuti pendidikan kembali (aktif kuliah) setelah cuti akademik harus diajukan secara tertulis selambat-lambatnya **1 (satu) bulan sebelum perkuliahan semester baru dimulai** dengan mengisi form aktif dan melakukan heregistrasi.

### Jawaban Oracle Context

Berdasarkan Pasal 24 ayat (4), pengajuan permohonan untuk mengikuti pendidikan kembali harus diajukan secara tertulis kepada Pimpinan PNC selambat-lambatnya 1 (satu) bulan sebelum perkuliahan semester baru dimulai.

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

Berdasarkan dokumen yang diberikan, Anda **masuk** ke dalam status **"Lulus Percobaan"**. 

Kriteria untuk status Lulus Percobaan meliputi:
* IPS $\geq$ 2,00 dan Jumlah sks nilai D > 4 dan Tidak memiliki nilai E **atau** 
* **1,75 $\le$ IPS dan/atau IPS < 2,00 dan Jumlah sks nilai D $\le$ 8 dan Tidak memiliki nilai E.**

Dengan kondisi IPS Anda sebesar 1,85 (berada di antara 1,75 dan 2,00), jumlah SKS nilai D Anda sebanyak 4 SKS ($\le$ 8), dan tidak memiliki nilai E, maka Anda memenuhi kriteria tersebut.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, **ya, Anda masih bisa masuk status "Lulus Percobaan"**. 

Berdasarkan kriteria Status Kelulusan Semester pada Pasal 17 ayat (3), salah satu ketentuan untuk mendapatkan status **Lulus Percobaan** adalah:
* $1,75 \le \text{IPS}$ dan/atau $\text{IPS} < 2,00$ **dan** Jumlah sks nilai D $\le 8$ **dan** Tidak memiliki nilai E.

Dengan kondisi Anda (IPS 1,85, tidak ada nilai E, dan nilai D 4 SKS, di mana $1,75 \le 1,85 < 2,00$ dan $4 \le 8$), Anda memenuhi kriteria tersebut.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, tidak ditemukan informasi mengenai status "Lulus Percobaan". 

Berdasarkan Pasal 28, jenis status kenaikan tingkat pada tiap akhir semester hanya terbagi menjadi 2 (dua), yaitu:
a. Lulus
b. Tidak Lulus

Dengan rincian IPS Anda yang bernilai 1,85 (kurang dari 2,00), maka status kenaikan tingkat Anda adalah **Tidak Lulus**, di mana kriteria "Tidak Lulus" meliputi IPS < 2,00. Sanksi yang diberikan untuk mahasiswa yang dinyatakan Tidak Lulus adalah *Drop Out*.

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

Berdasarkan dokumen yang diberikan, **ya**, Anda dapat langsung dikenai sanksi surat pemberhentian/dikeluarkan dari Politeknik (Drop Out). 

Hal ini diatur dalam ketentuan ketidakhadiran tanpa izin yang menyatakan:
*"Tidak hadir berturut-turut selama tiga hari tanpa ijin | Surat pemberhentian/ dikeluarkan dari Politeknik | Drop Out"*

### Jawaban Hybrid RAG

Ya, berdasarkan dokumen yang ada, ketidakhadiran tanpa izin berturut-turut selama tiga hari tanpa izin akan dikenakan sanksi berupa surat pemberhentian/dikeluarkan dari Politeknik (Drop Out).

### Jawaban Oracle Context

Berdasarkan dokumen yang tersedia, Anda tidak langsung diberhentikan (Drop Out). 

Berdasarkan Pasal 18 ayat (1) Peraturan Akademik Politeknik Negeri Cilacap, ketentuan sanksi untuk ketidakhadiran tanpa izin dalam satu semester adalah sebagai berikut:
* Tidak hadir tanpa izin 16 jam: Mendapat surat peringatan pertama.
* Tidak hadir tanpa izin 24 jam: Mendapat surat peringatan kedua.
* Tidak hadir tanpa izin 32 jam: Mendapat surat peringatan ketiga.
* Tidak hadir tanpa izin $\ge$ 38 jam: Diberhentikan dari PNC.

Karena total jam tidak hadir tanpa izin Anda adalah 18 jam, maka Anda akan mendapatkan **surat peringatan pertama**, bukan langsung diberhentikan.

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

Berdasarkan dokumen yang diberikan, masa berlaku Surat Peringatan I (SP 1) adalah **3 bulan**. Jika dalam masa tersebut Anda melakukan kesalahan yang sama, maka akan mendapatkan SP 2.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, masa berlaku Surat Peringatan I (SP 1) adalah **3 bulan**. Jika melakukan kesalahan yang sama dalam masa tersebut, mahasiswa akan mendapatkan SP 2.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, informasi mengenai masa berlaku Surat Peringatan (SP 1) sebelum hangus tidak ditemukan. 

Dokumen hanya menyebutkan ketentuan mengenai jumlah jam ketidakhadiran tanpa izin untuk mendapatkan surat peringatan, di mana tidak hadir tanpa izin sebanyak 16 jam akan mendapatkan surat peringatan pertama (Pasal 18 ayat 1 huruf a).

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

Berdasarkan dokumen yang diberikan, berikut adalah syarat administratif pengajuan beasiswa dan alasan penghentian beasiswa bagi mahasiswa PNC:

**Syarat Administratif Pengajuan Beasiswa (Pasal 40):**
1. Terdaftar pada tahun akademik yang sedang berjalan dengan menunjukkan kartu tanda mahasiswa yang berlaku;
2. Tidak sedang atau mengambil cuti akademik;
3. Tidak terkena kasus atau sanksi akademik dan/atau administratif;
4. Tidak sedang menerima beasiswa/ikatan dinas pada tahun atau periode yang sama dari PNC atau instansi lainnya.

**Alasan Penghentian Beasiswa (Pasal 44):**
Beasiswa dapat dipertimbangkan untuk dihentikan apabila:
1. Penerima beasiswa melanggar ketentuan atau peraturan/tata tertib yang berlaku di PNC;
2. Tidak terdaftar lagi sebagai mahasiswa PNC;
3. Terbukti menerima beasiswa, ikatan dinas, atau bentuk tunjangan belajar lainnya;
4. Terbukti data permohonan beasiswa tidak diisi secara benar;
5. Penerima beasiswa mengambil cuti akademik.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, berikut adalah syarat administratif pengajuan beasiswa dan alasan penghentian beasiswa bagi mahasiswa PNC:

**Syarat Administratif Pengajuan Beasiswa (Pasal 40):**
1. Terdaftar pada tahun akademik yang sedang berjalan dengan menunjukkan kartu tanda mahasiswa yang berlaku;
2. Tidak sedang atau mengambil cuti akademik;
3. Tidak terkena kasus atau sanksi akademik dan/atau administratif;
4. Tidak sedang menerima beasiswa/ikatan dinas pada tahun atau periode yang sama dari PNC atau instansi lainnya.

**Alasan Penghentian Beasiswa (Pasal 44):**
Beasiswa dapat dipertimbangkan untuk dihentikan apabila:
1. Penerima beasiswa melanggar ketentuan atau peraturan/tata tertib yang berlaku di PNC;
2. Tidak terdaftar lagi sebagai mahasiswa PNC;
3. Terbukti menerima beasiswa, ikatan dinas, atau bentuk tunjangan belajar lainnya;
4. Terbukti data permohonan beasiswa tidak diisi secara benar;
5. Penerima beasiswa mengambil cuti akademik.

### Jawaban Oracle Context

Mohon maaf, informasi mengenai syarat administratif dan alasan penghentian beasiswa bagi mahasiswa PNC tidak ditemukan di dalam dokumen konteks yang diberikan.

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

Berdasarkan dokumen yang diberikan, **ya, Anda bisa mengajukannya**. 

Jika Mahasiswa, orang tua mahasiswa, atau pihak lain yang membiayai mengalami penurunan kemampuan ekonomi (antara lain dikarenakan bencana alam dan/atau non-alam), mahasiswa dapat mengajukan:
a. Pembebasan UKT;
b. Pengurangan UKT;
c. Perubahan kelompok UKT; atau
d. Pembayaran UKT secara mengangsur.

### Jawaban Hybrid RAG

Ya, Anda bisa mengajukannya. Berdasarkan dokumen yang ada, dalam hal Mahasiswa, orang tua mahasiswa, atau pihak lain yang membiayai Mahasiswa mengalami penurunan kemampuan ekonomi (antara lain dikarenakan bencana alam dan/atau non alam), mahasiswa dapat mengajukan:
a. Pembebasan UKT;
b. Pengurangan UKT;
c. Perubahan kelompok UKT; atau
d. Pembayaran UKT secara mengangsur.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan:

1. **Pengurangan UKT:** PNC memberikan pengurangan pembayaran UKT (paling banyak 50%) **hanya jika** memenuhi persyaratan berikut:
   - Paling rendah semester 9 pada program Sarjana Terapan dan memiliki sisa mata kuliah yang belum ditempuh paling banyak 6 SKS; atau
   - Paling rendah semester 7 pada program Diploma Tiga dan memiliki sisa mata kuliah yang belum ditempuh paling banyak 6 SKS.
   *(Informasi mengenai syarat pengurangan UKT akibat penurunan kemampuan ekonomi di luar kondisi semester akhir tersebut tidak disebutkan).*

2. **Pembebasan UKT:** PNC membebaskan kewajiban pembayaran UKT bagi mahasiswa yang:
   - Sedang melaksanakan cuti kuliah; atau
   - Telah menyelesaikan seluruh beban studi yang diwajibkan.

3. **Solusi untuk Penurunan Ekonomi:** Jika Anda atau orang tua mengalami penurunan kemampuan ekonomi yang mengakibatkan belum bisa membayar UKT tepat waktu, Orang Tua/Wali mahasiswa dapat mengusulkan:
   a. Perubahan UKT;
   b. Pembayaran UKT secara mengangsur; atau
   c. Penundaan pembayaran UKT. 

   Usulan tersebut nantinya akan melalui proses verifikasi dan validasi oleh tim yang ditetapkan oleh Direktur, dengan tata cara pengusulan yang diatur dalam POS tersendiri.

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

Ya, ada mekanisme tersebut. Berdasarkan ketentuan yang berlaku:

1. **Pemberhentian Sementara:** Pemberhentian sementara dari kegiatan akademik dapat diberikan kepada mahasiswa yang disebabkan ketidakhadiran melebihi 320 jam dalam satu semester ajaran karena sakit.
2. **Kesempatan Mengulang:** Mahasiswa yang diberhentikan sementara diberikan kesempatan untuk mengulang seluruh mata kuliah pada semester yang sama pada tahun ajaran berikutnya (kesempatan mengulang hanya diberikan satu kali jika tersedia kapasitas).
3. **Cara Pengajuan:** Pengajuan permohonan untuk mengikuti pendidikan kembali harus diajukan secara tertulis kepada pimpinan PNC selambat-lambatnya satu bulan sebelum perkuliahan semester baru dimulai.

### Jawaban Hybrid RAG

Ya, ada mekanisme tersebut. Berdasarkan dokumen yang berlaku di Politeknik Negeri Cilacap (Pasal 18 tentang Pemberhentian Sementara dari Kenaikan Semester):

1. **Pemberhentian sementara** dari kegiatan akademik dapat diberikan kepada mahasiswa yang disebabkan ketidakhadiran melebihi 320 jam dalam satu semester ajaran karena sakit.
2. Mahasiswa yang diberhentikan sementara diberikan kesempatan untuk **mengulang seluruh mata kuliah** pada semester yang sama pada tahun ajaran berikutnya.
3. Kesempatan mengulang tersebut **hanya diberikan satu kali** jika tersedia kapasitas pada tahun ajaran berikutnya.
4. Pengajuan permohonan untuk mengikuti pendidikan kembali harus diajukan **secara tertulis pada pimpinan PNC selambat-lambatnya satu bulan sebelum perkuliahan semester baru dimulai**.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, tidak ada informasi mengenai mekanisme "pemberhentian sementara dari kenaikan semester" atau aturan terkait ketidakhadiran melebihi 320 jam. 

Namun, bagi mahasiswa yang mengalami sakit, Anda dapat mengajukan **Cuti Akademik** dengan ketentuan sebagai berikut (berdasarkan Pasal 24):
1. Pengajuan cuti akademik karena sakit ditetapkan melalui rapat Program Studi dan Jurusan dengan mengisi form cuti.
2. Durasi cuti akademik adalah 1 (satu) tahun atau 2 (dua) semester.
3. Mahasiswa yang cuti akademik diberikan kesempatan untuk mengulang seluruh mata kuliah pada semester yang sama pada tahun ajaran berikutnya (kesempatan mengulang hanya diberikan 1 kali jika tersedia kapasitas).
4. Cuti dapat dilakukan paling cepat pada semester dua dan tidak ada tanggungan administrasi pada semester sebelumnya.
5. Cuti akademik mulai berlaku setelah ditetapkan dengan Surat Keputusan Direktur PNC.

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

Berdasarkan dokumen yang diberikan, Ya, PNC menyelenggarakan program Diploma Satu (D1) dan Diploma Dua (D2) (sebagaimana tercantum dalam Pasal 5 ayat 3). 

Berikut adalah rincian beban SKS minimalnya:
* **Program Diploma Satu (D1):** Sekurang-kurangnya **36 sks** yang dijadwalkan selama 2 semester.
* **Program Diploma Dua (D2):** Sekurang-kurangnya **72 sks** yang dijadwalkan selama 4 semester.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, Politeknik Negeri Cilacap (PNC) menyelenggarakan program pendidikan Diploma dan Sarjana Terapan. Secara spesifik, beban studi minimal untuk program-program tersebut adalah:

* **Diploma Satu (D1):** Sekurang-kurangnya 36 sks yang dijadwalkan selama 2 semester.
* **Diploma Dua (D2):** Sekurang-kurangnya 72 sks yang dijadwalkan selama 4 semester.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, program pendidikan yang diselenggarakan oleh Politeknik Negeri Cilacap (PNC) adalah **program pendidikan Diploma Tiga dan Sarjana Terapan** (Pasal 5 ayat 1). Informasi mengenai penyelenggaraan program Diploma Satu (D1) dan Diploma Dua (D2) tidak ditemukan di dalam konteks. 

Beban studi minimal yang tercantum dalam dokumen adalah untuk:
* Program Diploma Tiga: sekurang-kurangnya 108 (seratus delapan) sks.
* Sarjana Terapan: sekurang-kurangnya 144 (seratus empat puluh empat) sks.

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

Ya, benar. Berdasarkan dokumen, jika karena sesuatu hal derajat keberhasilan mahasiswa belum dapat ditentukan, maka kepadanya diberikan nilai T (tunda) yang berarti belum lengkap. Batas akhir penentuan nilai T (tunda) tersebut diatur dengan peraturan tersendiri.

### Jawaban Hybrid RAG

Ya, benar. Berdasarkan dokumen, jika karena sesuatu hal derajat keberhasilan mahasiswa belum dapat ditentukan (belum lengkap), maka kepadanya diberikan nilai T (tunda).

### Jawaban Oracle Context

Mohon maaf, informasi mengenai pemberian nilai T (Tunda) tidak ditemukan di dalam dokumen konteks yang tersedia.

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

Berdasarkan dokumen yang diberikan, aturan tersebut masih tertulis. Pada Pasal 17 ayat (5), dinyatakan bahwa "Nilai kelulusan praktikum minimal C."

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, aturan tersebut masih tertulis. Pada **Pasal 17 ayat (5)** disebutkan bahwa nilai kelulusan praktikum minimal C.

### Jawaban Oracle Context

Mohon maaf, informasi mengenai aturan bahwa nilai kelulusan mata kuliah praktikum minimal C tidak ditemukan di dalam dokumen konteks yang diberikan.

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

Berdasarkan dokumen yang tersedia:

* **SPI (Sumbangan Pengembangan Institusi):** Dikenakan bagi mahasiswa asing, mahasiswa kelas internasional, mahasiswa jalur kerja sama, dan mahasiswa yang masuk melalui jalur mandiri (Pasal 12 ayat 2).
* **IPI (Iuran Pengembangan Institusi):** Dikenakan kepada mahasiswa sebagai kontribusi untuk mengembangkan perguruan tinggi dan **hanya dibayarkan oleh mahasiswa jalur mandiri** pada awal perkuliahan (Pasal 12 angka 38 / Pasal 6 ayat 2).

### Jawaban Hybrid RAG

Berdasarkan konteks dokumen yang diberikan, Sumbangan Pengembangan Institusi (SPI) atau Iuran Pengembangan Institusi (IPI) dikenakan bagi mahasiswa asing, mahasiswa kelas internasional, mahasiswa jalur kerja sama, serta mahasiswa yang masuk melalui jalur mandiri.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, informasi mengenai apakah mahasiswa jalur kerja sama atau mahasiswa asing dikenakan biaya SPI/IPI tidak ditemukan. 

Dokumen hanya menyebutkan bahwa Iuran Pengembangan Institusi (IPI) dikenakan bagi mahasiswa yang masuk melalui jalur mandiri (Pasal 6 ayat 2).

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

Berdasarkan dokumen yang diberikan, informasi mengenai ketentuan transisi atau keberlakuan aturan bagi mahasiswa angkatan sebelumnya (seperti angkatan 2022) tidak ditemukan di dalam konteks. Dokumen hanya menyebutkan bahwa Peraturan Akademik ini (yang ditetapkan pada 10 Juni 2025) berlaku mulai tanggal ditetapkan.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, Peraturan Akademik Politeknik Negeri Cilacap Tahun 2025 ditetapkan berdasarkan Keputusan Direktur Politeknik Negeri Cilacap Nomor 206/PL43/HK.03.01/2025 dan dinyatakan **berlaku mulai tanggal ditetapkan** (yaitu 10 Juni 2025). Peraturan ini berfungsi sebagai norma yang digunakan sebagai pedoman dalam mengatur dan menetapkan hak serta kewajiban peserta didik dalam mengikuti kegiatan akademik di Politeknik Negeri Cilacap. 

Informasi spesifik mengenai transisi atau apakah mahasiswa angkatan 2020 wajib mengikuti aturan 2025 tidak ditemukan secara rinci di dalam konteks dokumen. Namun, berdasarkan Pasal 46 ayat (4), Peraturan Akademik 2025 berlaku sejak tanggal ditetapkan.

### Jawaban Oracle Context

Berdasarkan Keputusan Direktur Politeknik Negeri Cilacap Nomor 206/PL43/HK.03.01/2025, Peraturan Akademik Politeknik Negeri Cilacap Tahun 2025 berlaku untuk **seluruh mahasiswa** Politeknik Negeri Cilacap terhitung mulai saat ditetapkan (10 Juni 2025), dan peraturan akademik sebelumnya dinyatakan sudah **tidak berlaku**. Oleh karena itu, Anda sudah wajib mengikuti Peraturan Akademik 2025.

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

Berdasarkan dokumen yang diberikan, **ya**, Anda sudah memenuhi ketentuan untuk mendapatkan Surat Peringatan Pertama (SP I). 

Berdasarkan ketentuan pada tabel sanksi ketidakhadiran (Pasal 49), mahasiswa yang tidak hadir tanpa izin **$\ge$ 10 jam** akan mendapatkan **Surat Peringatan I** (dengan masa berlaku 3 bulan).

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, **ya, Anda sudah terkena Surat Peringatan I (Pertama)**. 

Berdasarkan ketentuan sanksi ketidakhadiran tanpa izin:
* **Tidak hadir tanpa izin ≥ 10 jam** akan mendapatkan **Surat Peringatan I** (dengan masa berlaku 3 bulan, dan jika melakukan kesalahan yang sama akan mendapatkan SP 2). 
*(Catatan: Pada Pasal 18 ayat 1, disebutkan juga bahwa akumulasi 16 jam mendapat SP 1, namun berdasarkan tabel pada Pasal 49, batas minimal untuk Surat Peringatan I adalah tidak hadir tanpa izin ≥ 10 jam).*

### Jawaban Oracle Context

Berdasarkan dokumen yang ada, Anda **belum** dikenakan Surat Peringatan Pertama (SP 1). 

Berdasarkan Pasal 18 ayat (1) huruf a, mahasiswa baru akan mendapatkan surat peringatan pertama jika tidak hadir tanpa izin sebanyak **16 (enam belas) jam**. Karena Anda baru membolos sebanyak 12 jam, jumlah tersebut belum mencapai batas ketentuan untuk mendapatkan SP 1.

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

Berdasarkan dokumen yang diberikan, masa studi maksimal (termasuk masa cuti) bagi mahasiswa Program Sarjana Terapan adalah **16 (enam belas) semester**, dan masa cuti akademik ikut dihitung ke dalam batas masa studi maksimal tersebut.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, batas masa studi maksimal (termasuk masa cuti) bagi mahasiswa Program Sarjana Terapan adalah selama **16 (enam belas) semester**, dan masa cuti akademik **ikut dihitung** di dalam batas tersebut.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan:

* Batas maksimal masa studi untuk mahasiswa Program Sarjana Terapan adalah **16 (enam belas) semester**.
* Ya, masa cuti akademik **ikut dihitung** dalam batas masa studi maksimal tersebut (dinyatakan "termasuk masa cuti").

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

Berdasarkan dokumen yang diberikan, berikut adalah jawaban untuk pertanyaan Anda:

* **Maksimal pengajuan cuti akademik:** Untuk Program Diploma Tiga (D3), mahasiswa dapat mengajukan permohonan cuti sebanyak **3 (tiga) kali**.
* **Syarat awal cuti akademik:** Cuti dapat dilakukan paling cepat pada **semester dua** dan **tidak ada tanggungan administrasi** pada semester sebelumnya. Selain itu, pengajuan cuti harus melalui rapat Program Studi dan Jurusan dengan mengisi form cuti, serta baru berlaku setelah ditetapkan melalui Surat Keputusan Direktur PNC.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, berikut adalah ketentuan mengenai permohonan cuti akademik:

* **Maksimal pengajuan cuti akademik:** Mahasiswa Program Diploma Tiga dapat mengajukan permohonan cuti sebanyak **3 (tiga) kali**.
* **Syarat awal cuti:** 
  1. Pengajuan cuti dapat dilakukan paling cepat pada semester dua.
  2. Tidak ada tanggungan administrasi pada semester sebelumnya.
  3. Ditetapkan melalui rapat Program Studi dan Jurusan dengan mengisi form cuti (serta mulai berlaku setelah ditetapkan melalui Surat Keputusan Direktur PNC).

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan:

1. **Maksimal pengajuan cuti akademik:** Untuk mahasiswa Program Diploma Tiga (D3), Anda dapat mengajukan permohonan cuti sebanyak **3 (tiga) kali** selama kuliah.
2. **Syarat awal cuti akademik:** 
   - Pengajuan cuti dapat dilakukan paling cepat pada semester dua.
   - Tidak ada tanggungan administrasi pada semester sebelumnya.
   - Mengajukan permohonan karena sakit, melahirkan, atau hal-hal lain yang dianggap perlu melalui rapat Program Studi dan Jurusan dengan mengisi form cuti.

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

Menurut aturan yang berlaku di Politeknik Negeri Cilacap, Mahasiswa yang tidak membayar UKT sesuai batas waktu yang ditentukan maka dianggap dan dinyatakan “CUTI”.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang berlaku, mahasiswa yang tidak membayar UKT sesuai batas waktu yang ditentukan maka dianggap dan dinyatakan **“CUTI”**.

### Jawaban Oracle Context

Menurut aturan yang berlaku, mahasiswa yang tidak membayar UKT sesuai batas waktu yang ditentukan maka dianggap dan dinyatakan “CUTI”.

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

Berdasarkan dokumen yang diberikan:

1. **Apakah wajib dilaksanakan tepat pada semester 5?**
   Ya, mahasiswa diwajibkan melakukan magang industri selama satu semester pada semester 5.

2. **Setara berapa SKS?**
   Magang industri tersebut setara dengan 20 (dua puluh) satuan kredit semester.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, terdapat dua ketentuan mengenai magang industri:

1. **Waktu pelaksanaan:** Berdasarkan Pasal 19 ayat (1), mahasiswa diwajibkan melakukan magang industri selama satu semester pada semester 5. Namun, berdasarkan Pasal 21 ayat (1), disebutkan bahwa mahasiswa program Diploma Tiga dan Sarjana Terapan wajib melaksanakan magang di dunia usaha, industri, dan kerja yang relevan dengan durasi 1 (satu) semester.
2. **Besar SKS:** Berdasarkan Pasal 21 ayat (1), durasi 1 semester tersebut setara dengan 20 (dua puluh) satuan kredit semester.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, magang industri wajib dilaksanakan dengan durasi **1 (satu) semester** atau setara dengan **20 (dua puluh) satuan kredit semester (SKS)**. 

Namun, informasi mengenai apakah magang tersebut wajib dilaksanakan *tepat pada semester 5* tidak ditemukan di dalam konteks dokumen.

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

Ya, Tugas Akhir dapat digantikan dengan program kegiatan yang diselenggarakan kementerian yang dinilai setara dengan Tugas Akhir (TA) oleh Koordinator Program Studi sesuai dengan ketentuan dan peraturan yang berlaku.

### Jawaban Hybrid RAG

Ya, Tugas Akhir di PNC dapat digantikan dengan program kegiatan yang diselenggarakan oleh kementerian, asalkan dinilai setara dengan Tugas Akhir oleh Koordinator Program Studi sesuai dengan ketentuan dan peraturan yang berlaku.

### Jawaban Oracle Context

Ya, Tugas Akhir dapat digantikan dengan program kegiatan yang diselenggarakan oleh kementerian, asalkan dinilai setara dengan Tugas Akhir (TA) oleh Koordinator Program Studi sesuai dengan ketentuan dan peraturan yang berlaku.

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

Ya, berdasarkan dokumen, lulusan pendidikan vokasi PNC **wajib** mengikuti wisuda. 

Syarat-syarat yang harus dipenuhi agar diperbolehkan mengikuti wisuda adalah:
1. Lulusan sudah memenuhi syarat yudisium kelulusan.
2. Lulusan memenuhi poin minimal SPM.
3. Lulusan sudah mendaftarkan diri pada bagian administrasi akademik.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang tersedia, berikut adalah ketentuannya:

**1. Kewajiban Mengikuti Wisuda:**
Lulusan pendidikan vokasi PNC **wajib** mengikuti wisuda.

**2. Syarat agar Diperbolehkan Mengikuti Wisuda:**
Lulusan diperbolehkan mengikuti wisuda jika memenuhi syarat-syarat berikut:
* Telah memenuhi syarat yudisium kelulusan;
* Memenuhi poin minimal SPM; dan
* Sudah mendaftarkan diri pada bagian administrasi akademik.

*(Catatan: Persyaratan dan tata cara wisuda lebih lanjut diatur tersendiri dengan Surat Keputusan Direktur).*

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, tidak disebutkan secara spesifik apakah lulusan *wajib* mengikuti acara wisuda. Namun, lulusan diperbolehkan mengikuti wisuda jika memenuhi syarat-syarat berikut:

1. Sudah memenuhi syarat yudisium kelulusan.
2. Memenuhi poin minimal SPM (Sistem Poin Mahasiswa).
3. Sudah mendaftarkan diri pada bagian administrasi akademik.

Selain itu, persyaratan dan tata cara wisuda secara lebih rinci akan diatur tersendiri dengan Surat Keputusan Direktur.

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

Berdasarkan dokumen yang diberikan, terdapat dua ketentuan mengenai rentang persentase bobot nilai dan sebutan untuk nilai huruf:

**1. Berdasarkan Pasal 26 Ayat (1) & Ayat (4):**
* **Rentang Persentase Bobot Nilai:**
  * Ujian Akhir Semester (UAS): 20 - 50%
  * Ujian Tengah Semester (UTS): 20 - 50%
  * Nilai Lain-lain: 20 - 50%
  *(Total keseluruhan persentase adalah 100%)*
* **Sebutan Huruf Mutu:**
  * **A:** Istimewa
  * **AB:** Sangat Baik

**2. Berdasarkan Pasal 15 Ayat (1) & Ayat (2):**
* **Rentang Persentase Bobot Nilai:**
  * Ujian Akhir Semester (UAS): 20 - 40%
  * Ujian Tengah Semester (UTS): 20 - 40%
  * Nilai Lain: 20 - 40%
  *(Total keseluruhan persentase adalah 100%)*
* **Sebutan Huruf Mutu:**
  * **A:** Sangat Memuaskan *(Catatan: Pada tabel lain di pasal ini, huruf AB juga tertulis dengan sebutan "Istimewa")*

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, terdapat dua ketentuan mengenai rentang persentase bobot nilai dan sebutan huruf mutu yang tercantum dalam konteks:

**1. Ketentuan Pertama (Pasal 26):**
*   **Persentase Bobot Nilai:**
    *   Ujian Akhir Semester (UAS): 20 - 50%
    *   Ujian Tengah Semester (UTS): 20 - 50%
    *   Nilai Lain-lain: 20 - 50%
    *(Total keseluruhan 100%)*
*   **Sebutan Nilai Huruf Mutu:**
    *   **A** (Angka 4,00): Istimewa
    *   **AB** (Angka 3,50): Sangat Baik

**2. Ketentuan Kedua (Pasal 15):**
*   **Persentase Bobot Nilai:**
    *   Ujian Akhir Semester (UAS): 20 - 40%
    *   Ujian Tengah Semester (UTS): 20 - 40%
    *   Nilai Lain: 20 - 40%
    *(Total keseluruhan 100%)*
*   **Sebutan Nilai Huruf Mutu:**
    *   **A** (Angka 4,00): Sangat Memuaskan
    *   **AB** (Angka 3,5): Istimewa

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan:

1. **Rentang persentase bobot nilai:**
   * Ujian Akhir Semester (UAS): 20 - 50%
   * Ujian Tengah Semester (UTS): 20 - 50%
   * Nilai Lain-lain: 20 - 50%
   (Dengan total keseluruhan persentase komponen penilaian adalah 100%).

2. **Sebutan untuk nilai huruf:**
   * Nilai Huruf **A**: Istimewa
   * Nilai Huruf **AB**: Sangat Baik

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

Berdasarkan dokumen yang diberikan, jika Anda lulus program Diploma Tiga (D3) tepat waktu (3 tahun) dengan IPK 2,65 (yang masuk dalam kategori IPK $\le$ 2,75), predikat kelulusan yang Anda dapatkan adalah **Lulus**.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, untuk mahasiswa program Diploma Tiga dengan masa studi tepat waktu (3 tahun) dan IPK 2,65 (yang masuk dalam kategori IPK $\le$ 2,75), predikat kelulusan yang didapatkan adalah **Lulus**.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, jika Anda lulus D3 tepat waktu dalam 3 tahun dengan IPK 2,65 (yang berarti IPK $\le 2,75$), maka predikat kelulusan yang Anda dapatkan adalah **Lulus**.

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

Berdasarkan ketentuan beban studi (Pasal 5 ayat 7), distribusi beban studi untuk **semester satu dan semester dua paling banyak adalah 20 (dua puluh) sks**. 

Oleh karena itu, Anda tidak diperbolehkan mengambil 22 SKS pada semester 1 karena melebihi batas maksimal yang telah ditentukan.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, Anda **tidak boleh** mengambil beban studi sebanyak 22 SKS pada semester 1. 

Ketentuan distribusi beban studi untuk semester satu dan semester dua adalah **paling banyak 20 (dua puluh) sks**.

### Jawaban Oracle Context

Tidak boleh. Berdasarkan ketentuan distribusi beban studi pada Pasal 5 ayat (7) huruf a, pada semester satu dan semester dua, mahasiswa paling banyak dapat mengambil 20 (dua puluh) sks.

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

Berdasarkan dokumen yang tersedia (Pasal 31 ayat 2 tentang Ijazah), selain menunjukkan sertifikat TOEFL, persyaratan dalam pengambilan ijazah kelulusan di PNC adalah sertifikat TOEFL tersebut harus diselenggarakan oleh PNC atau lembaga lain sesuai dengan Surat Keputusan Direktur. 

*(Catatan: Berdasarkan dokumen yang diberikan, tidak disebutkan adanya syarat dokumen lain selain sertifikat TOEFL untuk pengambilan ijazah).*

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, persyaratan dalam pengambilan ijazah kelulusan di PNC adalah dengan menunjukkan **sertifikat TOEFL** yang diselenggarakan oleh PNC atau lembaga lain sesuai dengan Surat Keputusan Direktur (Pasal 31 ayat 2). 

Tidak ada persyaratan lain selain sertifikat TOEFL yang disebutkan dalam konteks untuk pengambilan ijazah kelulusan tersebut.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, selain sertifikat TOEFL, syarat yang diperlukan untuk pengambilan ijazah kelulusan adalah memenuhi persyaratan Sistem Poin Mahasiswa (SPM).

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

Berdasarkan dokumen yang diberikan, konsekuensi terberat yang akan Anda terima jika gagal memperbaiki nilai melalui remidi adalah penetapan status akademik Anda berdasarkan Pasal 28 ayat (3). 

Berdasarkan Pasal 28 ayat (3) tentang kriteria kenaikan tingkat, mahasiswa yang **memiliki nilai E** akan mendapatkan status **Tidak Lulus**. Selanjutnya, berdasarkan Pasal 28 ayat (4), sanksi yang diberikan untuk mahasiswa yang dinyatakan Tidak Lulus setelah rapat kenaikan tingkat dan/atau yudisium adalah **Drop Out**.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, konsekuensi yang akan Anda terima jika belum berhasil memperbaiki nilai melalui remidi adalah status Anda akan ditetapkan berdasarkan evaluasi hasil belajar (Pasal 28 ayat 3). 

Berdasarkan kriteria status kenaikan tingkat, kepemilikan nilai E akan menempatkan Anda pada status **"Tidak Lulus"**. Konsekuensi dari status Tidak Lulus setelah rapat kenaikan tingkat dan/atau yudisium adalah sanksi **Drop Out (DO)**, yang kemudian akan ditetapkan dalam Surat Keputusan Direktur.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, konsekuensi terberat yang akan Anda terima jika dinyatakan "Tidak Lulus" (karena memiliki nilai E) setelah rapat kenaikan tingkat dan/atau yudisium adalah **Drop Out (DO)**. Mahasiswa yang dinyatakan Drop Out akan ditetapkan dalam Surat Keputusan Direktur.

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

Berdasarkan dokumen yang diberikan, perbuatan bertindik dan memakai anting-anting bagi laki-laki termasuk dalam **pelanggaran kategori sedang** (Pasal 13 ayat 3 huruf d). 

Sanksi yang dikenakan untuk pelanggaran kategori sedang adalah **peringatan tertulis** berupa surat peringatan pertama, kedua, atau ketiga (Pasal 14 ayat 2 dan ayat 4).

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan:

1. **Kategori Pelanggaran:** 
   Mahasiswa laki-laki yang bertindik dan memakai anting-anting di lingkungan kampus masuk dalam pelanggaran **kategori sedang** (sebagaimana diatur dalam Pasal 13 ayat 3 huruf d).

2. **Jenis Sanksi:**
   Karena pelanggaran tersebut masuk dalam kategori sedang (Pasal 13 ayat 3), sanksi yang dikenakan adalah **peringatan tertulis** berupa surat peringatan pertama, kedua, atau ketiga (sebagaimana diatur dalam Pasal 14 ayat 4 huruf a).

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan:

* **Kategori Pelanggaran:** Tindakan mahasiswa laki-laki memakai anting-anting termasuk dalam larangan **kategori sedang** (Pasal 13 ayat 3 huruf d).
* **Jenis Sanksi:** Sanksi yang dikenakan adalah **peringatan tertulis** berupa surat peringatan pertama, kedua, atau ketiga (Pasal 14 ayat 2 dan ayat 4).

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

Berdasarkan dokumen yang diberikan, berikut adalah perbandingan sanksi untuk Mahasiswa A dan Mahasiswa B:

* **Mahasiswa A (Membawa senjata tajam):**
  Membawa senjata tajam termasuk dalam pelanggaran larangan kategori berat (Pasal 13 ayat 4 huruf c). Sanksi yang diberikan untuk pelanggaran berat berupa **skorsing atau pemberhentian sebagai Mahasiswa (Drop Out/DO)** berdasarkan usulan dari Jurusan dan ditetapkan melalui Surat Keputusan Direktur (Pasal 14 ayat 5 huruf c).

* **Mahasiswa B (Mengulangi pelanggaran memakai sandal di kelas hingga 3 kali peringatan lisan):**
  Memakai sandal termasuk dalam pelanggaran kategori ringan (Pasal 13 ayat 2 huruf b) yang dikenakan sanksi peringatan lisan (Pasal 14 ayat 3 huruf a & b). Berdasarkan Pasal 14 ayat 4 huruf b, **pengulangan terhadap Peringatan Lisan sebanyak 3 (tiga) kali** akan berakibat pada pemberian sanksi **Peringatan Tertulis** (berupa surat peringatan pertama, kedua, atau ketiga).

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, berikut adalah perbandingan sanksi untuk kedua mahasiswa tersebut:

1. **Mahasiswa A (Membawa senjata tajam ke kampus):**
   * Tindakan membawa senjata tajam termasuk dalam pelanggaran **kategori berat** (Pasal 13 ayat 4 huruf c).
   * Sanksi yang diberikan berupa **skorsing atau pemberhentian sebagai Mahasiswa PNC (Drop Out)**, berdasarkan usulan dari Jurusan dan ditetapkan melalui Surat Keputusan Direktur (Pasal 14 ayat 5 huruf c).

2. **Mahasiswa B (Mengulangi pelanggaran memakai sandal di kelas hingga 3 kali peringatan lisan):**
   * Memakai sandal di dalam kampus merupakan pelanggaran **kategori ringan** yang dikenakan sanksi peringatan lisan (Pasal 13 ayat 2 huruf b dan Pasal 14 ayat 3 huruf a).
   * Berdasarkan aturan pengulangan, mahasiswa yang mendapatkan peringatan lisan sebanyak 3 kali akan dikenakan sanksi **Peringatan Tertulis** (berupa surat peringatan pertama, kedua, atau ketiga) (Pasal 14 ayat 4 huruf b dan c, serta Pasal 48 ayat 3).

### Jawaban Oracle Context

Berdasarkan dokumen peraturan Politeknik Negeri Cilacap, berikut adalah perbandingan sanksi untuk Mahasiswa A dan Mahasiswa B:

* **Mahasiswa A** (membawa senjata tajam ke kampus): Masuk dalam kategori larangan **berat** (Pasal 13 ayat 4 huruf c). Sanksi yang diberikan berupa **skorsing atau pemberhentian sebagai Mahasiswa PNC (Drop Out/DO)** berdasarkan usulan dari Jurusan dan ditetapkan melalui Surat Keputusan Direktur (Pasal 14 ayat 5).
* **Mahasiswa B** (memakai sandal yang merupakan pelanggaran ringan, dengan pengulangan peringatan lisan sebanyak 3 kali): Masuk dalam kategori larangan **sedang** (Pasal 14 ayat 4 huruf b: pengulangan terhadap Peringatan Lisan sebanyak 3 kali merupakan pelanggaran kategori sedang). Sanksi yang diberikan berupa **Peringatan Tertulis** (surat peringatan pertama, kedua, atau ketiga) (Pasal 14 ayat 4).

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

Berdasarkan dokumen yang diberikan, untuk mahasiswa Sarjana Terapan dengan masa studi di atas 4 tahun hingga 8 tahun ($4\text{ th} < \text{ masa studi} \le 8\text{ th}$), predikat kelulusan yang diperoleh adalah **Sangat Memuaskan**, tanpa memandang besaran IPK (termasuk pada rentang IPK 3,51 s.d. 4,00).

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, untuk mahasiswa Sarjana Terapan yang masa studinya melebihi waktu normal (4 tahun < masa studi ≤ 8 tahun) dengan IPK 3,65 (berada pada rentang IPK 3,51 s.d. 4,00), predikat kelulusan Anda adalah **Sangat Memuaskan**.

### Jawaban Oracle Context

Berdasarkan ketentuan pada konteks, untuk program Sarjana Terapan dengan masa studi lebih dari 4 tahun hingga 8 tahun ($4 \text{ th} < \text{ masa studi} \le 8\text{ th}$) dan IPK antara 3,51 sampai dengan 4,00, predikat kelulusan Anda adalah **Sangat Memuaskan**.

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

Berdasarkan dokumen yang diberikan, berikut adalah ketentuannya:

1. **Jumlah jam kompensasi:** Informasi mengenai jumlah spesifik jam kerja kompensasi yang harus dijalani untuk 16 jam bolos tidak ditemukan di dalam konteks.
2. **Status catatan ketidakhadiran:** Kompensasi **tidak mengurangi jumlah ketidakhadiran** yang tercantum dalam laporan semester. Oleh karena itu, catatan ketidakhadiran Anda tidak kembali menjadi 0 jam. 

Ketidakhadiran tanpa izin akan terus dijumlahkan dalam satu semester, di mana tidak hadir tanpa izin sebanyak 16 jam akan mendapatkan surat peringatan pertama (SP 1) dari pimpinan PNC.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, berikut adalah jawabannya:

1. **Jumlah jam kerja kompensasi:** Informasi mengenai jumlah spesifik jam kerja kompensasi yang harus dijalani untuk 16 jam bolos tidak ditemukan di dalam konteks.
2. **Status catatan ketidakhadiran setelah kompensasi:** Kompensasi yang dilakukan **tidak mengurangi jumlah ketidakhadiran** yang tercantum dalam laporan semester (seperti yang dinyatakan dalam Pasal 18 ayat 3). Oleh karena itu, catatan ketidakhadiran Anda tidak kembali menjadi 0 jam, sehingga Anda tetap akan mendapatkan Surat Peringatan (SP) pertama karena aturan menetapkan bahwa tidak hadir tanpa izin 16 jam mendapat surat peringatan pertama.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, berikut adalah jawabannya:

1. **Jumlah jam kerja kompensasi yang harus dijalani:** Kompensasi diberikan sebanyak 3 (tiga) kali dari waktu keterlambatan dan ketidakhadiran yang tidak diizinkan. Karena Anda tidak hadir tanpa izin selama 16 jam, maka jam kerja kompensasi yang harus Anda jalani adalah $16 \times 3 = 48$ jam.
2. **Status catatan ketidakhadiran dan Surat Peringatan (SP):** Kompensasi **tidak mengurangi jumlah ketidakhadiran** yang tercantum dalam laporan semester. Oleh karena itu, catatan ketidakhadiran Anda tidak kembali menjadi 0 jam, dan akumulasi ketidakhadiran tanpa izin sebanyak 16 jam tetap mendapatkan surat peringatan pertama (SP 1) sesuai dengan ketentuan pada Pasal 18 ayat (1) huruf a.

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

Berdasarkan kriteria status kenaikan tingkat semester, Anda dinyatakan **Tidak Lulus**. 

Alasannya, salah satu syarat untuk mendapatkan status **Lulus** pada kenaikan tingkat adalah tidak ada nilai mata kuliah Pendidikan Agama, Kewarganegaraan, Pancasila, atau Bahasa Indonesia yang mendapat nilai D. Karena Anda mendapatkan nilai D pada mata kuliah Pancasila, maka Anda masuk dalam kriteria "Tidak Lulus".

### Jawaban Hybrid RAG

Berdasarkan kriteria kenaikan tingkat semester yang tercantum dalam dokumen, Anda dinyatakan **Tidak Lulus** naik tingkat. 

Meskipun IPS Anda ≥ 2,00 dan tidak memiliki nilai E serta tidak memiliki nilai D pada mata kuliah inti Program Studi, salah satu kriteria status "Tidak Lulus" adalah jika **nilai mata kuliah Pendidikan Agama, Kewarganegaraan, Pancasila, atau Bahasa Indonesia mendapat nilai D** (dalam kasus Anda, mata kuliah Pancasila mendapat nilai D).

### Jawaban Oracle Context

Berdasarkan kriteria yang tercantum dalam dokumen, Anda dinyatakan **Tidak Lulus** naik tingkat. 

Hal ini dikarenakan salah satu kriteria status "Tidak Lulus" adalah jika mahasiswa mendapat nilai D pada mata kuliah Pancasila, meskipun IPS Anda ≥ 2,00 dan tidak memiliki nilai E maupun nilai D pada mata kuliah inti Program Studi.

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

Berdasarkan dokumen yang diberikan, berikut adalah informasi terkait pertanyaan Anda:

1. **Pengurangan UKT:** 
   Bagi mahasiswa program Diploma Tiga pada semester 7 (tujuh) yang memiliki sisa mata kuliah yang belum ditempuh paling banyak 6 satuan kredit semester (sks), PNC memberikan pengurangan pembayaran UKT paling banyak **50% (lima puluh persen)** dari besaran UKT.

2. **Kewajiban UKT saat Cuti Kuliah:** 
   PNC **membebaskan kewajiban pembayaran UKT** bagi mahasiswa yang sedang melaksanakan cuti kuliah.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang berlaku di Politeknik Negeri Cilacap:

1. **Pengurangan UKT:** 
   Mahasiswa program Diploma Tiga pada semester 7 yang memiliki sisa mata kuliah yang belum ditempuh paling banyak 6 sks dapat mengajukan pengurangan pembayaran UKT paling banyak **50% (lima puluh persen)** dari besaran UKT.

2. **Kewajiban UKT saat Cuti Kuliah:** 
   Mahasiswa dengan status cuti kuliah **dibebaskan dari kewajiban membayar UKT**.

### Jawaban Oracle Context

Berdasarkan informasi yang ada dalam konteks:

1. **Maksimal pengurangan UKT:** Anda dapat mengajukan pengurangan pembayaran UKT maksimal sebesar **50% (lima puluh persen)** dari besaran UKT, karena Anda telah memenuhi syarat sebagai mahasiswa program Diploma Tiga paling rendah semester 7 dengan sisa mata kuliah yang belum ditempuh paling banyak 6 SKS (Anda memiliki 4 SKS).
2. **Kewajiban UKT jika cuti kuliah:** PNC **membebaskan kewajiban pembayaran UKT** bagi mahasiswa yang sedang melaksanakan cuti kuliah.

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

Berdasarkan dokumen yang diberikan, ketentuan mengenai masa studi maksimal adalah sebagai berikut:
* Masa studi maksimal (termasuk masa cuti) bagi program Sarjana Terapan adalah **16 (enam belas) semester** (Pasal 5 ayat 8 huruf b).

Mahasiswa dalam kasus tersebut telah menempuh kuliah aktif 10 semester dan mengambil cuti akademik sebanyak 4 kali (masing-masing 1 tahun atau 2 semester, sehingga total cuti adalah 8 semester). Total masa studi dan cuti yang telah dijalani adalah 10 + 8 = **18 semester**.

Karena 18 semester melebihi batas maksimal masa studi 16 semester untuk program Sarjana Terapan, maka mahasiswa tersebut **sudah melampaui batas maksimal masa studi**.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, masa studi maksimal (termasuk masa cuti) bagi program Sarjana Terapan adalah **16 (enam belas) semester**. 

Mahasiswa tersebut telah menempuh 10 semester kuliah aktif dan pernah mengambil cuti akademik sebanyak 4 kali (di mana durasi cuti akademik adalah 1 tahun atau 2 semester per pengajuan, sehingga total durasi cutinya adalah $4 \times 2 = 8$ semester). Total masa studi dan cuti yang telah digunakan adalah $10 + 8 = 18$ semester.

Dengan demikian, mahasiswa tersebut **sudah melampaui** batas maksimal masa studi karena total waktu yang digunakan (18 semester) melebihi batas maksimal 16 semester yang ditentukan.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, masa studi maksimal (termasuk masa cuti) untuk Program Sarjana Terapan adalah selama 16 (enam belas) semester. 

Karena mahasiswa tersebut telah menempuh kuliah aktif selama 10 semester dan mengambil cuti akademik sebanyak 4 kali (masing-masing 1 tahun atau total 8 semester), maka total masa studi yang telah ia gunakan adalah **18 semester** (10 semester aktif + 8 semester cuti). 

Dengan demikian, mahasiswa tersebut **sudah melampaui batas maksimal masa studi** yang ditentukan, yaitu 16 semester.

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

Berdasarkan dokumen yang diberikan, pelanggaran terkait merokok atau merokok elektrik di lingkungan kampus termasuk dalam kategori **sedang** (Pasal 13 ayat 3 huruf b). 

Terkait sanksi bagi mahasiswa yang melakukan pengulangan atas pelanggaran kategori sedang hingga mendapatkan surat peringatan ketiga, ketentuan pada Pasal 14 ayat (5) huruf b menyebutkan bahwa:
**Pengulangan atas pelanggaran kategori sedang mendapatkan surat peringatan ketiga**, dan sanksi atas pelanggaran berat berupa **skorsing atau pemberhentian sebagai Mahasiswa PNC (Drop Out)** berdasarkan usulan dari Jurusan dan ditetapkan melalui Surat Keputusan Direktur.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, merokok atau merokok elektrik di lingkungan kampus termasuk dalam pelanggaran **kategori sedang** (Pasal 13 ayat 3 huruf b). 

Terkait sanksi untuk pengulangan pelanggaran kategori sedang, Pasal 14 ayat 5 huruf b menyatakan bahwa:
**"Pengulangan atas pelanggaran kategori sedang mendapatkan surat peringatan ketiga."**

Karena mahasiswa tersebut sudah mendapatkan surat peringatan ketiga akibat pelanggaran merokok elektrik yang berulang, dokumen tidak menyebutkan adanya sanksi lanjutan yang spesifik selain diterimanya surat peringatan ketiga tersebut.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, sanksi lanjutan yang mengancam mahasiswa tersebut adalah skorsing atau Drop Out (DO). Aturan ini merujuk pada Pasal 14 ayat (5) huruf b, di mana pengulangan atas pelanggaran kategori sedang (di mana merokok elektrik di lingkungan kampus termasuk dalam kategori sedang pada Pasal 13 ayat (3) huruf b) yang mendapatkan surat peringatan ketiga akan dikenakan sanksi skorsing atau Drop Out.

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

Berdasarkan dokumen yang diberikan, setiap lulusan dengan predikat kelulusan dapat mengikuti wisuda jika telah memenuhi syarat yudisium kelulusan, memenuhi poin minimal SPM, dan sudah mendaftarkan diri pada bagian administrasi akademik. 

Berdasarkan tabel predikat kelulusan, mahasiswa D3 yang lulus tepat waktu (3 tahun) dengan IPK 2,70 (masuk dalam kategori IPK $\le$ 2,75) akan mendapatkan predikat kelulusan **"Lulus"**. 

Karena Anda telah memenuhi syarat yudisium kelulusan, poin minimal SPM, dan pendaftaran administrasi akademik, serta ketentuan predikat kelulusan mencakup predikat "Lulus", Anda diperbolehkan untuk mengikuti wisuda.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, **ya, Anda boleh mengikuti wisuda**. 

Berdasarkan ketentuan Pasal 32, lulusan diperbolehkan mengikuti wisuda jika memenuhi syarat-syarat berikut:
1. Sudah memenuhi syarat yudisium kelulusan,
2. Memenuhi poin minimal SPM, dan
3. Sudah mendaftarkan diri pada bagian administrasi akademik.

Mengenai predikat kelulusan Anda (IPK 2,70 dengan masa studi tepat waktu Diploma Tiga selama 3 tahun), dalam tabel predikat kelulusan dikategorikan dengan status "Lulus". Setiap lulusan yang memiliki predikat kelulusan tersebut dapat mengikuti wisuda asalkan memenuhi ketiga syarat di atas.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, Anda **boleh** mengikuti wisuda. Syaratnya adalah:
1. Sudah memenuhi syarat yudisium kelulusan,
2. Memenuhi poin minimal SPM, dan
3. Sudah mendaftarkan diri pada bagian administrasi akademik.

Ketiga syarat tersebut sudah Anda sebutkan terpenuhi, dan setiap lulusan dengan predikat kelulusan pada Pasal 30 ayat (12) dapat mengikuti wisuda. (Dengan IPK 2,70 dan lulus tepat waktu D3, predikat kelulusan Anda adalah "Lulus").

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

Berdasarkan dokumen yang diberikan, perbuatan menyalin laporan praktik/praktikum termasuk dalam **tindak kecurangan akademis** yang dikategorikan sebagai **pelanggaran kategori sedang**. 

Sanksi untuk pelanggaran kategori sedang berupa peringatan tertulis (Surat Peringatan), atau skorsing/Drop Out apabila merupakan pengulangan dari pelanggaran sedang yang berujung pada surat peringatan ketiga.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, tindakan menyalin laporan praktik/praktikum termasuk dalam **kategori sedang** (Pasal 13 ayat 3 huruf c). 

Oleh karena itu, sanksi yang dikenakan adalah **peringatan tertulis** (surat peringatan pertama, kedua, atau ketiga) sebagaimana diatur dalam Pasal 14 ayat 4 huruf a, yang menyatakan bahwa peringatan tertulis diberikan bagi mahasiswa yang melakukan pelanggaran terhadap Pasal 13 ayat (3).

### Jawaban Oracle Context

Berdasarkan dokumen peraturan yang berlaku, menyalin laporan praktik/praktikum termasuk dalam **kategori sedang** (Pasal 13 ayat 3 huruf c). Oleh karena itu, sanksi yang diberikan adalah **peringatan tertulis** (Pasal 14 ayat 4 huruf a).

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

Berdasarkan kriteria status kenaikan tingkat pada Pasal 28 ayat (3), Anda dinyatakan **Lulus**. 

Kriteria kelulusan tersebut adalah:
* IPS ≥ 2,00 (IPS Anda 2,60)
* Tidak memiliki nilai E (Anda tidak memiliki nilai E)
* Tidak ada nilai mata kuliah Pendidikan Agama, Kewarganegaraan, Pancasila, atau Bahasa Indonesia yang mendapat nilai D (Nilai MKWU Anda minimal B)
* Jumlah SKS nilai D pada mata kuliah inti Program Studi ≤ 3 SKS *(Catatan: Skenario Anda menyebutkan memiliki 4 SKS nilai D, namun batas maksimal pada kriteria adalah ≤ 3 SKS. Mohon maaf, berdasarkan aturan tertulis bahwa jumlah SKS nilai D pada mata kuliah inti harus ≤ 3 SKS, jika Anda memiliki 4 SKS nilai D, secara kriteria strict pada teks konteks Anda masuk dalam kategori Tidak Lulus. Mohon periksa kembali jumlah SKS nilai D Anda apakah dapat ditekan menjadi maksimal 3 SKS).*

### Jawaban Hybrid RAG

Berdasarkan kriteria status kenaikan tingkat semester pada Pasal 28 ayat (3), status Anda adalah **Tidak Lulus**. 

Hal ini dikarenakan salah satu syarat untuk mendapatkan status **Lulus** pada kenaikan tingkat adalah jumlah SKS nilai D pada mata kuliah inti Program Studi maksimal 3 SKS ($\le 3$ SKS), sedangkan Anda memiliki 4 SKS nilai D pada mata kuliah inti Program Studi.

### Jawaban Oracle Context

Berdasarkan kriteria pada Pasal 28 ayat (3), status Anda adalah **Tidak Lulus**, karena salah satu syarat status Lulus adalah jumlah SKS nilai D pada mata kuliah inti Program Studi harus $\le$ 3 SKS, sedangkan Anda memiliki 4 SKS nilai D.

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

Berdasarkan konteks dokumen yang diberikan, bentuk pembelajaran "penelitian, perancangan, atau pengembangan dan pengabdian kepada masyarakat" tidak secara tersurat dirinci dalam Pasal 20 ayat (1). 

Di dalam Pasal 20 ayat (1), bentuk pembelajaran di PNC yang disebutkan secara spesifik adalah:
a. Kuliah;
b. Seminar;
c. Praktikum dan atau praktik;
d. Magang Industri;
e. Kegiatan lain baik didalam maupun diluar perguruan tinggi yang ditentukan oleh kementerian;
f. Dan atau bentuk pembelajaran lainnya yang ditetapkan oleh Direktur.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, informasi mengenai rincian bentuk pembelajaran pada Pasal 20 ayat (1) tidak tercantum secara lengkap di dalam teks konteks (hanya mencantumkan poin a sampai f, di mana poin d adalah Magang Industri dan poin e adalah kegiatan lain, sementara teks untuk penelitian, perancangan, atau pengembangan tidak terlihat pada bagian ayat (1) yang termuat di konteks). 

Oleh karena itu, informasi untuk memastikan apakah bentuk-bentuk pembelajaran tersebut benar-benar tercantum di Pasal 20 ayat (1) tidak ditemukan dalam dokumen.

### Jawaban Oracle Context

Berdasarkan konteks dokumen yang diberikan, bentuk pembelajaran yang secara tersurat tercantum di Pasal 20 ayat (1) adalah:
a. Kuliah;
b. Seminar;
c. Praktikum dan atau praktik;
d. Magang Industri;
e. Kegiatan lain baik didalam maupun diluar perguruan tinggi yang ditentukan oleh kementerian;
f. Dan atau bentuk pembelajaran lainnya yang ditetapkan oleh Direktur.

Meskipun Pasal 20 ayat (9) menyebutkan "penelitian, perancangan, atau pengembangan dan pengabdian kepada masyarakat sebagaimana dimaksud pada ayat (1)", rincian istilah tersebut secara spesifik **tidak tercantum** di dalam teks Pasal 20 ayat (1) pada dokumen yang diberikan. Informasi terkait hal tersebut tidak ditemukan di dalam konteks ayat (1).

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

Berdasarkan dokumen yang diberikan, rentang IPK yang dimaksud pada tabel Pasal 30 ayat (12) adalah **3,01 sd. 3,50**. 

Dengan IPK 3,25 yang berada pada rentang tersebut dan masa studi lulus tepat waktu (Diploma Tiga = 3 tahun; Sarjana Terapan = 4 tahun), predikat kelulusan Anda adalah **Sangat Memuaskan**.

### Jawaban Hybrid RAG

Berdasarkan tabel pada Pasal 30 ayat (12), rentang IPK yang dimaksud pada kolom tersebut adalah **3,01 sd. 3,50**. 

Dengan IPK 3,25 (yang berada pada rentang 3,01 sd. 3,50) dan lulus tepat waktu, predikat kelulusan Anda adalah **Sangat Memuaskan**.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, rentang IPK yang dimaksud pada tabel Pasal 30 ayat (12) adalah "3,01 sd. 3,50". 

Bagi mahasiswa yang lulus tepat waktu dengan IPK 3,25, predikat kelulusan Anda adalah **Sangat Memuaskan**.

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

Berdasarkan Pasal 30 ayat (11) Peraturan Akademik, terdapat **3 (tiga)** jenis predikat kelulusan, yaitu:
1. Dengan pujian (cum laude)
2. Sangat memuaskan
3. Memuaskan

### Jawaban Hybrid RAG

Berdasarkan Pasal 30 ayat (11) dokumen tersebut, predikat kelulusan terdiri atas **3 (tiga)** jenis, yaitu:
1. Dengan pujian (*cum laude*)
2. Sangat memuaskan
3. Memuaskan

### Jawaban Oracle Context

Berdasarkan Pasal 30 ayat (11), terdapat 3 (tiga) jenis predikat kelulusan, yaitu:
1. Dengan pujian (cum laude)
2. Sangat memuaskan
3. Memuaskan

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

Berdasarkan dokumen yang diberikan, informasi mengenai skor minimal nilai TOEFL yang disyaratkan untuk pengambilan ijazah tidak ditemukan. Dokumen hanya menyebutkan bahwa nilai TOEFL tersebut ditetapkan tersendiri dengan Surat Keputusan Direktur (Pasal 31) atau dengan peraturan tersendiri (Pasal 21).

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, informasi mengenai nilai atau skor minimal TOEFL untuk pengambilan ijazah tidak disebutkan secara spesifik. Dokumen hanya menyatakan bahwa nilai TOEFL tersebut ditetapkan tersendiri dengan Surat Keputusan Direktur.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, informasi mengenai skor minimal sertifikat TOEFL tidak disebutkan secara spesifik di dalam konteks. Nilai TOEFL tersebut ditetapkan tersendiri dengan Surat Keputusan Direktur. 

Oleh karena itu, informasi tentang skor minimal tersebut tidak ditemukan dalam dokumen.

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

Berdasarkan dokumen yang diberikan, tidak disebutkan secara spesifik jumlah atau angka minimal poin SPM (Sistem Poin Mahasiswa) yang wajib dikumpulkan untuk mendaftar wisuda. Dokumen hanya menyatakan bahwa salah satu syarat untuk mengikuti wisuda adalah lulusan tersebut **memenuhi poin minimal SPM** (Pasal 32 ayat 2 huruf b). 

Untuk mengetahui jumlah angka minimal poin SPM tersebut, Anda dapat merujuk pada buku pedoman yang ditetapkan berdasarkan Surat Keputusan Direktur sebagaimana disebutkan dalam Pasal 36 ayat 3.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, tidak disebutkan jumlah angka atau nilai pasti mengenai poin minimal SPM yang wajib dikumpulkan untuk mendaftar wisuda. Dokumen hanya menyatakan bahwa salah satu syarat lulusan diperbolehkan mengikuti wisuda adalah "memenuhi poin minimal SPM" (Pasal 32 ayat 2 huruf b). 

Untuk mengetahui jumlah angka minimal poin SPM tersebut, Anda dapat merujuk pada buku pedoman yang ditetapkan berdasarkan Surat Keputusan Direktur mengenai jenis kegiatan dan ketentuan perhitungan poin SPM (sebagaimana disebutkan dalam Pasal 36 ayat 3).

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, informasi mengenai jumlah spesifik poin minimal SPM yang wajib dikumpulkan tidak tercantum. Informasi tersebut tidak ditemukan di dalam konteks.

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

Berdasarkan dokumen yang diberikan, ketentuan masa studi maksimal (termasuk masa cuti) di PNC bergantung pada program pendidikan yang Anda tempuh:

* **Program Diploma Tiga:** Masa studi maksimal adalah **12 (dua belas) semester**. Jika Anda berada di program ini dan sudah menempuh 13 semester, maka Anda **sudah melewati** batas maksimal masa studi.
* **Program Sarjana Terapan:** Masa studi maksimal adalah **16 (enam belas) semester**. Jika Anda berada di program ini dan sudah menempuh 13 semester, maka Anda **belum melewati** batas maksimal masa studi.

### Jawaban Hybrid RAG

Berdasarkan dokumen yang diberikan, ketentuan masa studi maksimal (termasuk masa cuti) di Politeknik Negeri Cilacap (PNC) tergantung pada program pendidikan yang Anda tempuh:

1. **Program Diploma Tiga:** Masa studi maksimal adalah **12 (dua belas) semester**. Jika Anda telah kuliah selama 13 semester, maka Anda **sudah melewati** batas maksimal masa studi.
2. **Program Sarjana Terapan:** Masa studi maksimal adalah **16 (enam belas) semester**. Jika Anda berada di program ini dan telah kuliah selama 13 semester, maka Anda **belum melewati** batas maksimal masa studi.

### Jawaban Oracle Context

Berdasarkan dokumen yang diberikan, masa studi maksimal (termasuk masa cuti) untuk program Diploma Tiga adalah 12 semester, sedangkan untuk program Sarjana Terapan adalah 16 semester. 

Jika Anda mengambil program Diploma Tiga, masa studi 13 semester berarti Anda **sudah melewati** batas maksimal masa studi. Namun, jika Anda mengambil program Sarjana Terapan, masa studi 13 semester **belum melewati** batas maksimal masa studi.
