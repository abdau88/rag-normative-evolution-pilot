# Tahap 1 — Audit Korpus: Peraturan Akademik PNC 2020 vs 2025

- **Tanggal audit:** 2026-12-23
- **Skrip:** `scripts/stage1_audit.py` (PyMuPDF 1.28.2, `page.get_text("text")` dan `page.find_tables()`)
- **Output mesin:** `outputs/stage1_audit_summary.json`
- **Teks mentah:** `data/extracted/raw_2020.txt`, `data/extracted/raw_2025.txt` (ekstraksi vanilla tanpa perbaikan; antarhalaman dipisah karakter form-feed `\f`)
- **File asli** `data/raw/*.pdf` tidak diubah (hanya dibaca).

> **Catatan metode.** Bagian 1–2 dan rujukan silang dihasilkan otomatis oleh skrip. Bagian 3–5 (perbandingan substansi, Ketentuan Penutup) disusun dengan membaca langsung teks hasil ekstraksi. Teks dari halaman **hasil scan** tidak ada di hasil ekstraksi. Kutipan dari halaman tersebut adalah **transkripsi visual manual** dari render halaman dan selalu diberi tanda **[SCAN]**.

---

## 0. Temuan Kunci untuk Desain Eksperimen RAG

1. **Klausul pemberlakuan dan pencabutan tidak terbaca oleh parser vanilla.** Halaman SK Direktur (2020 hlm 7–10, 2025 hlm 1–3) dan **Pasal 46 Penutup versi 2025 (hlm 33)** berupa gambar scan tanpa lapisan teks. Akibatnya informasi seperti "aturan mana yang berlaku" dan "aturan lama dicabut" **hilang sepenuhnya** dari `raw_2025.txt`. Pipeline RAG berbasis ekstraksi vanilla tidak akan bisa menjawab pertanyaan temporal semacam itu.
2. **Kedua versi tidak punya pasal "Ketentuan Peralihan".** Peralihan hanya diatur di diktum SK: Peraturan Akademik 2025 berlaku "untuk seluruh mahasiswa" sejak 10 Juni 2025, dan "peraturan akademik sebelumnya dinyatakan tidak berlaku". Tidak ada pembedaan per angkatan, dan SK 2020 tidak disebut nomornya.
3. **Seluruh tabel rusak saat diekstrak.** Sel tabel dibaca per kolom atau per sel menjadi baris-baris lepas. Sel gabungan (merged cell) kehilangan rentangnya. Tabel tanpa garis tidak terdeteksi sebagai tabel. Aturan inti yang berbentuk tabel (konversi nilai, status semester/DO, predikat kelulusan, SP ketidakhadiran) termasuk yang paling rawan.
4. **Ada salah ketik di dokumen sumber, bukan kesalahan ekstraksi** (diverifikasi visual): 2020 Pasal 15 A = "Sangat Memuaskan", AB = "Istimewa" (urutan tertukar); 2025 Pasal 30 ayat (12) "3,01 sd.,50".
5. **Penomoran pasal kedua versi tidak sejajar** (57 pasal → 46 pasal, BAB disusun ulang). Contoh: "Cuti Akademik" adalah Pasal 11 (2020) tetapi Pasal 24 (2025). Ini menjadi sumber kebingungan versi yang menantang untuk benchmark.

---

## 1. Profil File dan Jenis Halaman

| Atribut | 2020 (`perak2020.pdf`) | 2025 (`perak2025.pdf`) |
|---|---|---|
| Format | PDF, 1,65 MB | PDF, 1,11 MB |
| Producer/Creator | iLovePDF (gabungan) | PFU PDF Library / PaperStream Capture (scanner) |
| Jumlah halaman | 43 | 33 |
| Total karakter terekstrak | 54.865 | 51.431 |
| Karakter/halaman (min / rata-rata / maks) | 0 / 1.276 / 3.808 | 0 / 1.559 / 2.492 |
| Halaman < 100 karakter | 1, 7, 8, 9, 10 | 1, 2, 3, 33 |
| Isi halaman tersebut | 1 = sampul; 7 = Berita Acara Senat No. 075/PL43.A04/2020; 8 = daftar hadir senat; 9–10 = SK Direktur No. 334/PL.43/HK.02/2020 | 1–2 = SK Direktur No. 206/PL43/HK.03.01/2025; 3 = sampul; 33 = **Pasal 46 Penutup** dan tanda tangan |
| Sifat dokumen | **Hibrida**: 38 halaman teks asli dan 5 halaman scan | **Hibrida**: 29 halaman teks asli dan 4 halaman scan |

Semua halaman ber-karakter rendah memuat tepat 1 gambar dan 0 teks, sehingga dipastikan **hasil scan**. Halaman lainnya adalah teks asli (tidak ada OCR di dalam PDF). Halaman 2–6 versi 2020 berisi Visi dan Misi institusi dan prodi. Bagian ini berupa teks asli tetapi bukan isi peraturan (noise untuk retrieval).

## 2. Header/Footer, Nomor Halaman, dan Tabel

### 2.1 Header/footer berulang dan nomor halaman

| | 2020 | 2025 |
|---|---|---|
| Header berulang | `N / 30` di baris pertama 30 halaman (hlm 14–43). Header ini sekaligus nomor halaman | `N \| P e r a t u r a n A k a d e m i k P N C 2 0 2 5` (huruf berspasi) di 27 halaman. Hlm 4–5 tanpa "2025" |
| Footer berulang | tidak ada | tidak ada |
| Nomor halaman terdeteksi | 30 halaman | 29 halaman (menyatu dengan header) |
| False positive tepi halaman | `Pasal #` (12 halaman, karena judul pasal sering di awal halaman) | `Pasal #` (10), `#.` (14, penanda list yatim di akhir halaman) |
| Daftar Isi | hlm 11–13 (berpola titik-titik, plus nomor SK) | hlm 4–5 (judul dan nomor halaman di baris terpisah) |

Nomor halaman dokumen **tidak sama** dengan nomor halaman PDF (2020: hlm-dok 1 = hlm-PDF 14; 2025: hlm-dok 1 = hlm-PDF 4). Ini perlu dicatat untuk metadata sitasi.

### 2.2 Noise ekstraksi lain

| Metrik | 2020 | 2025 |
|---|---|---|
| Baris tidak kosong | 1.438 | 1.280 |
| Baris berisi 1 kata (pecahan teks rata-kiri-kanan) | **343** (24%) | 160 (13%) |
| Penanda list yatim (`1.` / `a.` sendirian di satu baris) | 28 | **265** |
| Baris hanya berisi spasi | 396 | 189 |
| Glyph Private-Use (bullet Wingdings, mis. `\uf02d`) | 77 | 0 |
| Karakter Unicode Math (rumus IPS/IPK, mis. `𝐼𝑃𝑆`) | 0 | 138 |
| Judul berspasi huruf | `T u j u a n`, `S a s a r a n` | header `P e r a t u r a n …` |

### 2.3 Halaman yang mengandung tabel

| Versi | Hlm PDF (terdeteksi `find_tables`) | Isi |
|---|---|---|
| 2020 | 24, 25, 27, 40 (**4 halaman**) | Ps 15 konversi nilai; Ps 17 status kelulusan semester; Ps 20 predikat yudisium; Ps 49 SP ketidakhadiran |
| 2020 | 21 (tidak terdeteksi) | Ps 10 jadwal kuliah. Tabel tanpa garis, teksnya **terlempar** ke bawah Pasal 11 (Cuti) |
| 2025 | 23, 24, 26 (**3 halaman**) | Ps 26 konversi nilai; Ps 28 status kenaikan tingkat; Ps 30(12) predikat kelulusan |

### 2.4 Sampel teks mentah dari halaman bertabel

Kutipan diambil apa adanya dari `raw_*.txt`. Hanya baris kosong yang dibuang agar ringkas.

**Sampel A — 2020, hlm 24, Pasal 15 ayat (2) "Nilai Mata Kuliah"** (tabel 8×4 terbaca per sel, satu sel per baris):
```
Nilai
Huruf Mutu
Angka
Sebutan
80-100
A
4,00
Sangat
Memuaskan
75-79,9
AB
3,5
Istimewa
65-74,9
B
3,00
Baik
...
<40
E
0
Gagal
```
Masalah: hubungan baris dan kolom hilang. Teks satu sel terpecah ("Sangat" / "Memuaskan"), sehingga chunker berbasis baris atau panjang bisa memotong di tengah satu baris tabel. Salah ketik sumber (A = "Sangat Memuaskan", AB = "Istimewa") ikut terbawa.

**Sampel B — 2025, hlm 26, Pasal 30 ayat (12) "Predikat Kelulusan"** (tabel dengan sel gabungan):
```
Masa Studi
(tahun)
I P K
3,51 sd.4,00
3,01 sd.,50
2,76 sd.3,00
<= 2,75
Tepat Waktu, yaitu:
Diploma Tiga = 3 tahun
Sarjana Terapan = 4 tahun
Dengan
Pujian
(Cumlaude)
Sangat
Memuaskan
Memuaskan
Lulus
Diploma Tiga:
3 th < masa studi ≤ 6 th
Sarjana Terapan:
4 th < masa studi ≤ 8th
Sangat Memuaskan
Memuaskan
Lulus
```
Masalah: di baris kedua (tidak tepat waktu), sel "Sangat Memuaskan" sebenarnya **menggabungkan 2 kolom IPK** (3,51–4,00 dan 3,01–3,50). Setelah ekstraksi hanya tersisa 3 nilai untuk 4 kolom IPK, sehingga model bisa salah memetakan (misalnya IPK 3,6 dan tidak tepat waktu → "Memuaskan"). Salah ketik sumber "3,01 sd.,50" juga terbawa.

Kasus serupa: tabel status 2020 (hlm 25) kehilangan batas logika "dan/atau" antarkriteria, dan tabel SP 2020 (hlm 40) mencampur kolom "masa berlaku" dengan kolom sanksi.

---

## 3. Peta Struktur Bab dan Pasal

### 3.1 Versi 2020 — 4 Bagian, 8 BAB, 57 Pasal

| Bagian / BAB | Judul | Pasal |
|---|---|---|
| Bagian Kesatu | Pendahuluan | 1–4 |
| Bagian Kedua | Peraturan Akademik dan Kemahasiswaan | |
| BAB I | Program Pendidikan | 5–8 |
| BAB II | Pelaksanaan Perkuliahan | 9–13 |
| BAB III | Evaluasi Prestasi Belajar | 14–19 |
| BAB IV | Kelulusan Mahasiswa | 20–22 |
| BAB V | Sarana dan Prasarana | 23–24 |
| BAB VI | Kemahasiswaan (termasuk Beasiswa Ps 35–44) | 25–44 |
| Bagian Ketiga | Peraturan Tata Tertib dan Disiplin | |
| BAB VII | Aturan dan Sanksi | 45–54 |
| BAB VIII | Pertanggungjawaban atas Kerusakan dan Kehilangan | 55–56 |
| Bagian Keempat | Penutup | 57 |

(Skrip mencatat BAB VIII sebagai 55–57 karena Bagian Keempat tidak berlabel BAB.)

### 3.2 Versi 2025 — 4 Bagian, 9 BAB, 46 Pasal

| Bagian / BAB | Judul | Pasal |
|---|---|---|
| Bagian Kesatu | Pendahuluan | 1–4 |
| Bagian Kedua | Peraturan Akademik dan Kemahasiswaan | |
| BAB I | Program Pendidikan | 5–6 |
| BAB II | Mahasiswa | 7–9 |
| BAB III | Tata Tertib Mahasiswa | 10–18 |
| BAB IV | Pelaksanaan Perkuliahan | 19–24 |
| BAB V | Evaluasi Hasil Belajar | 25–29 |
| BAB VI | Kelulusan Mahasiswa | 30–32 |
| BAB VII | Organisasi Mahasiswa | 33–41 |
| Bagian Ketiga | Lain-lain | |
| BAB VIII | Sarana dan Prasarana | 42–43 |
| BAB IX | Pertanggungjawaban atas Kerusakan dan Kehilangan | 44–45 |
| Bagian Keempat | Penutup | 46 **[SCAN, tidak ada di teks]** |

Skrip mendeteksi 46 pasal di Daftar Isi tetapi hanya 45 di badan teks. Pasal 46 hilang dari lapisan teks.

### 3.3 Pergeseran struktural utama

- **Dihapus di 2025:** Beasiswa (2020 Ps 35–44), Kapasitas Pendidikan (Ps 6), Jadwal Perkuliahan berbentuk tabel (Ps 10), Pemberhentian Sementara karena sakit >320 jam (Ps 18), Fasilitas Organisasi (Ps 34).
- **Baru di 2025:** Mahasiswa Baru/PKKMB (Ps 9), Kewajiban (Ps 11), Hak (Ps 12), Kegiatan Perkuliahan (Ps 20), Tugas Akhir (Ps 22), Perwalian Akademik (Ps 23), Remidi (Ps 29), Sistem Poin Mahasiswa (Ps 36).
- **Tata tertib dipindah** dari bagian akhir (2020 Bagian Ketiga, Ps 45–54) ke depan (2025 BAB III, Ps 10–18).

---

## 4. Perubahan Aturan Paling Konkret 2020 → 2025

| # | Topik | 2020 | 2025 |
|---|---|---|---|
| 1 | **Jenjang dan beban studi** | Ps 5(1),(3): Diploma (D1 ≥36 sks/2 smt, D2 ≥72/4, D3 ≥108/6, D4/Sarjana Terapan ≥144/8) | Ps 5(1),(3): **hanya D3** (≥108 sks/6 smt) **dan Sarjana Terapan** (≥144/8) |
| 2 | **Batas masa studi** | Tidak ada batas maksimum eksplisit. Ps 21(1) hanya menyebut "masa studi normal … perpanjangan masa studi yang diizinkan" | Ps 5(8): **maks. 12 semester (D3), 16 semester (STr), termasuk cuti** |
| 3 | **Definisi sks dan batas sks per semester** | Tidak diatur. Ps 9(4): sistem blok 2/3 praktik, 1/3 teori | Ps 5(4)–(7): 1 sks = 45 jam/semester (≈2,8 jam/minggu); **maks. 20 sks (smt 1–2), 24 sks (smt ≥3)** |
| 4 | **Evaluasi semester dan DO** | Ps 17: 3 status (Lulus / **Lulus Percobaan** / Tidak Lulus). Lulus: IPS ≥2,00, nilai D ≤4 sks, tanpa E. Tidak Lulus: IPS <1,75, atau D >8 sks, atau percobaan 2× berturut-turut, atau ada E → DO (ayat 4) | Ps 28: **2 status** (Lulus / Tidak Lulus, "Lulus Percobaan" dihapus). Lulus: IPS ≥2,00, tanpa E, **tanpa D pada MK Agama/PKn/Pancasila/B. Indonesia, D pada MK inti ≤3 sks**. Tidak Lulus juga mencakup **TA belum selesai melebihi masa tempuh kurikulum** → DO (ayat 4) |
| 5 | **Remidi / perbaikan nilai** | Tidak ada. Ps 20(2): jika D >8 sks saat yudisium, wajib mengulang tahun berikutnya | Ps 29 (baru): remidi untuk nilai D dan E pada semester berjalan, **nilai akhir maks. C** |
| 6 | **Cuti akademik** | Ps 11: minimal semester dua, izin tertulis Direktur, jangka 1 tahun (2 semester) | Ps 24: paling cepat semester dua **dan tanpa tanggungan administrasi**; 1 tahun kecuali mahasiswa yang hanya mengambil TA; **maks. 3× (D3) / 4× (STr)**; berlaku setelah SK Direktur. Ps 6(10): **tidak bayar UKT tepat waktu → dinyatakan "CUTI"** |
| 7 | **Syarat lulus dan predikat** | Ps 20(1): lulus jika IPK ≥2,00, lulus ujian TA, MKWU minimal C. Ps 20(7): predikat menurut waktu tempuh t = 3 / 3<t≤4 dengan syarat D ≤2 atau ≤4 sks | Ps 30(11)–(12): predikat berdasarkan **"tepat waktu" (D3 = 3 th, STr = 4 th)**; ada kategori baru **"Lulus" untuk IPK ≤2,75**; rentang tidak tepat waktu D3 3–6 th, STr 4–8 th. Syarat "IPK ≥2,00" tidak lagi disebut eksplisit |
| 8 | **Tugas Akhir** | Hanya Ps 14(6) (penilaian TA melalui Pedoman) dan Ps 20(1). (Berita Acara Senat: TA = 6 sks [SCAN]) | Ps 22 (baru): TA wajib bagi D3 dan STr; **dapat digantikan program kementerian yang dinilai setara oleh Koorprodi**; tim pembimbing dan penguji ditetapkan dengan SK Direktur |
| 9 | **Pembelajaran di luar kampus / ekuivalen MBKM** | Tidak ada | Ps 20(1)e: "kegiatan lain … di dalam maupun di luar perguruan tinggi yang ditentukan oleh kementerian"; Ps 20(8) luring/daring/bauran; Ps 25(2),(7) penilaian program kementerian; Ps 26(3)b,(5) nilai **lulus/tidak lulus**. (Istilah "MBKM" tidak muncul eksplisit) |
| 10 | **Magang industri** | Ps 19(1): wajib 1 semester **pada semester 5** | Ps 21(1): wajib bagi D3 dan STr, 1 semester **= 20 sks**, tanpa semester tertentu |
| 11 | **Komponen dan konversi nilai** | Ps 15(1): UAS/UTS/lainnya masing-masing **20–40%**; A "Sangat Memuaskan", AB "Istimewa" (tertukar), D = 1, E = 0 | Ps 26(1): masing-masing **20–50%**; A "Istimewa", AB "Sangat Baik"; bobot 2 desimal. Rentang angka dan huruf tetap sama |
| 12 | **Sanksi ketidakhadiran tanpa izin** | Ps 49(5) tabel: **SP I ≥10 jam, SP II ≥20, SP III ≥30, DO ≥38 jam atau 3 hari berturut-turut**; SP punya masa berlaku 3/6/9 bulan | Ps 18(1): **SP1 16 jam, SP2 24, SP3 32, DO ≥38 jam**; aturan "3 hari berturut-turut" dan masa berlaku SP dihapus; kompensasi 3× waktu absen (ayat 5), **tidak boleh berupa uang/barang** (ayat 7) |
| 13 | **Larangan dan sanksi disiplin** | Ps 45–49: daftar larangan tanpa tingkatan, sanksi lisan/tertulis | Ps 13–14: **3 kategori (ringan → peringatan lisan, sedang → SP, berat → skorsing/DO)**; larangan baru: plagiat (ringan), rokok elektrik, perjokian, perundungan dan pelecehan seksual verbal/daring (sedang), organisasi terlarang (berat) |
| 14 | **UKT / IPI** | Ps 12: SPI untuk mahasiswa asing, kelas internasional, jalur kerja sama, dan mandiri; ≤6 sks pada smt 9 (D4) / 7 (D3) → maks. 50% UKT; opsi **pembebasan**/pengurangan/perubahan kelompok/angsur | Ps 6: **IPI hanya jalur mandiri**, boleh diangsur 2×; pengurangan maks. 50% (syarat sama); opsi bila ekonomi menurun: perubahan/angsur/**penundaan** (opsi "pembebasan" dihapus); verifikasi oleh tim; POS |
| 15 | **Syarat wisuda dan ijazah** | Ps 21(2): sertifikat TOEFL; Ps 22: lulusan **wajib** ikut wisuda | Ps 31(2): TOEFL; Ps 32(1)–(2): wisuda **"dapat"** diikuti, syarat **poin minimal SPM**; Ps 36(2): SPM juga syarat pengambilan ijazah; Ps 9(3): PKKMB wajib |

---

## 5. Ketentuan Peralihan dan Ketentuan Penutup

**Tidak ada pasal berjudul "Ketentuan Peralihan" di kedua versi** (pencarian kata "peralihan" di kedua teks: 0 hasil). Pengaturan peralihan dan pencabutan hanya ada di **diktum SK Direktur**, yang seluruhnya berupa halaman scan.

### 5.1 Versi 2020

**Pasal 57 Penutup** (teks asli, hlm 43):
> 1. Pelaksanaan peraturan akademik adalah tanggung jawab dari Direktur.
> 2. Dalam hal-hal yang masih meragukan, Direktur setelah berkonsultasi dengan staf berhak memutuskan arti pasal dan ayat yang tercantum dalam peraturan akademik.
> 3. Peraturan akademik ini berlaku mulai tanggal ditetapkan.
>
> Ditetapkan di Cilacap, Pada tanggal ____ November 2020 (tanggal kosong di teks), DIREKTUR, ARIS TJAHYANTO

**SK Direktur No. 334/PL.43/HK.02/2020, 26 November 2020** [SCAN, hlm 10]:
> **Kedua**: Peraturan Akademik ini terdapat beberapa perubahan dalam pasal sebagai berikut: a. Pasal 5 ayat 1 dan 3 tentang penyebutan Diploma Empat disamakan dengan Permendikbud No. 25 Tahun 2020 yaitu Diploma Empat atau Sarjana Terapan. b. Pasal 11 tentang Cuti, terdapat penambahan "minimal pengambilan Cuti dapat dilaksanakan setiap semester dalam satu tahun" c. Pasal 12 Ayat 1 terdapat tambahan "membayar UKT secara penuh sesuai jadwal pembayaran semester yang telah di tentukan"
> **Ketiga**: Peraturan Akademik Politeknik Negeri Cilacap berlaku terhitung mulai saat ditetapkan untuk seluruh mahasiswa Politeknik Negeri Cilacap;
> **Kelima**: Keputusan Direktur ini mulai berlaku pada tanggal ditetapkan.

(SK 2020 tidak memuat klausul pencabutan. Berdasarkan diktum Kedua, dokumen 2020 adalah revisi dari versi sebelumnya.)

### 5.2 Versi 2025

**Pasal 46 Penutup** [SCAN, hlm 33, **tidak ada di `raw_2025.txt`**]:
> 1. Pelaksanaan Peraturan Akademik adalah tanggung jawab dari Direktur.
> 2. Dalam hal-hal yang masih meragukan, Direktur setelah berkonsultasi dengan unit terkait berhak memutuskan arti pasal dan ayat yang tercantum dalam Peraturan Akademik.
> 3. Ketentuan – ketentuan lain yang belum diatur dalam Peraturan Akademik ini dapat diatur dalam peraturan tersendiri.
> 4. Peraturan Akademik ini berlaku mulai tanggal ditetapkan.
>
> Ditetapkan di Cilacap, Pada tanggal 10 Juni 2025, DIREKTUR, RIYADI PURWANTO

**SK Direktur No. 206/PL43/HK.03.01/2025 tentang Pemberlakuan Peraturan Akademik Tahun 2025, 10 Juni 2025** [SCAN, hlm 1–2; angka "206" ditulis tangan]:
> **Kedua**: Peraturan Akademik Politeknik Negeri Cilacap berlaku terhitung mulai saat ditetapkan untuk seluruh mahasiswa Politeknik Negeri Cilacap.
> **Keempat**: Keputusan Direktur ini mulai berlaku pada tanggal ditetapkan, dengan ketentuan peraturan akademik sebelumnya dinyatakan tidak berlaku.

### 5.3 Implikasi

- **Tidak ada pembedaan angkatan.** Aturan 2025 berlaku untuk *seluruh* mahasiswa sejak 10 Juni 2025, termasuk angkatan yang masuk dengan aturan 2020. Tidak ada klausul *grandfathering* (misalnya untuk batas masa studi baru atau penghapusan status "Lulus Percobaan").
- **Pencabutan bersifat umum** ("peraturan akademik sebelumnya"), tanpa menyebut SK 334/PL.43/HK.02/2020.
- Seluruh informasi ini **hanya ada di halaman scan**. Pertanyaan benchmark bertipe "aturan mana yang berlaku untuk mahasiswa angkatan X?" tidak bisa dijawab dari ekstraksi vanilla. Ini menjadi kandidat kuat untuk menguji kegagalan *temporal/version awareness*.

---

## 6. Contoh Rujukan Silang

Skrip menemukan **11** kalimat rujukan di 2020 dan **34** di 2025. Contoh terpilih:

| # | Versi / Pasal | Kutipan | Jenis |
|---|---|---|---|
| 1 | 2025 Ps 14(3)a, (4)a, (5)a | "Melakukan pelanggaran terhadap **Pasal 13 ayat (2)**" / "(3)" / "(4)" | Antar-pasal (sanksi ↔ kategori larangan) |
| 2 | 2025 Ps 29(5) | "Mahasiswa yang belum berhasil perbaikan nilai akan ditetapkan statusnya berdasarkan **pasal 28 ayat (3)**." | Antar-pasal (remidi ↔ tabel status/DO) |
| 3 | 2025 Ps 32(1) | "Setiap lulusan dengan predikat kelulusan pada **pasal 30 ayat (12)** dapat mengikuti wisuda." | Antar-pasal → tabel |
| 4 | 2025 Ps 5(8) | "Masa studi maksimal (termasuk masa cuti) bagi mahasiswa **sebagaimana dimaksud pada ayat (3)** dapat diberikan dengan ketentuan sebagai berikut: …" | Antar-ayat |
| 5 | 2025 Ps 7(4) | "Penerimaan Mahasiswa sebagaimana dimaksud pada ayat (2) dilakukan melalui berbagai jalur yang ditetapkan oleh PNC dengan **mengacu pada peraturan yang berlaku**." | Eksternal, tidak spesifik |
| 6 | 2025 Ps 22(1) | "Tugas akhir adalah salah satu mata kuliah wajib, yang pelaksanaannya **mengacu pada Buku Pedoman Tugas Akhir** yang disahkan oleh Direktur." | Dokumen eksternal |
| 7 | 2025 Ps 20(9) | "Bentuk pembelajaran berupa penelitian, perancangan, atau pengembangan dan pengabdian kepada masyarakat **sebagaimana dimaksud pada ayat (1)** …" | **Rujukan menggantung**: ayat (1) tidak menyebut bentuk-bentuk tersebut |
| 8 | 2020 Ps 12(4) | "… Mahasiswa dibebaskan dari kewajiban membayar UKT **sebagaimana dimaksud pada ayat 1**." | Antar-ayat |
| 9 | 2020 Ps 17(7) | "Jenis dan sanksi atas pelanggaran **diatur dalam bagian 3 peraturan disiplin**." | Antar-bagian, informal (tanpa nomor pasal) |
| 10 | 2020 Ps 21(3) | "Nilai TOEFL **sebagaimana dimaksud pada ayat 2 (dua)** ditentukan dengan peraturan tersendiri." | Antar-ayat dan eksternal |
| 11 | 2020 Ps 20(5) | "Penilaian **seperti yang dimaksudkan dalam ayat (1) dan (3)** didasarkan atas IPK dan syarat–syarat lainnya." | Multi-ayat |

Rujukan antar-pasal eksplisit (jenis 1–3) hanya ada di 2025. Versi 2020 hanya memakai rujukan antar-ayat dan rujukan informal. Rujukan seperti #2 dan #3 membutuhkan *multi-hop retrieval* ke tabel yang strukturnya rusak (lihat §2.4).

---

## 7. Catatan untuk Tahap Berikutnya (belum dikerjakan)

- Halaman scan (2020: 7–10; 2025: 1–2, 33) perlu keputusan desain: tetap dikeluarkan (baseline vanilla) atau di-OCR sebagai kondisi perlakuan. Halaman sampul dan Visi-Misi (2020 hlm 1–6) adalah kandidat untuk dibuang.
- Rekonstruksi tabel (Ps 15/17/20/49 versi 2020; Ps 26/28/30 versi 2025) adalah kandidat variabel eksperimen (vanilla vs layout-aware).
- Metadata versi, nomor pasal, dan halaman dokumen perlu disimpan per chunk agar penomoran pasal yang tidak sejajar antarversi dapat dibedakan.
