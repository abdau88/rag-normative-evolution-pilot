"""
Tahap 2A - Korpus teks bersih terkontrol + evidence pack (pilot study RAG).

Input  : data/extracted/raw_2020.txt, raw_2025.txt (output Tahap 1, ekstraksi vanilla PyMuPDF,
         antarhalaman dipisah form-feed). File PDF asli di data/raw/ TIDAK disentuh.
Output : data/clean/clean_2020.md, data/clean/clean_2025.md
         outputs/stage2_cleaning_log.md
         outputs/stage2_evidence_pack.md

Pemakaian:  python scripts/stage2_prepare_corpus.py

ATURAN PEMBERSIHAN (reproducible; semua intervensi manual didefinisikan sebagai konstanta di file ini)
 R1  Buang halaman non-regulasi: 2020 hlm 1-8 (sampul, Visi-Misi, Berita Acara Senat, daftar hadir)
     dan 11-13 (Daftar Isi); 2025 hlm 3-5 (sampul, Daftar Isi).
 R2  Halaman scan tanpa lapisan teks diganti TRANSKRIPSI MANUAL (diverifikasi visual pada render 150 dpi):
     SK Direktur 2020 (hlm 9-10) dan 2025 (hlm 1-2) diletakkan paling atas; Pasal 46 Penutup 2025
     (hlm 33) diletakkan paling akhir.
 R3  Hapus header/nomor halaman berulang ("N / 30"; "N | P e r a t u r a n A k a d e m i k P N C ...").
 R4  Hapus karakter Private-Use (bullet Wingdings) dan normalisasi Unicode NFKC (huruf Math Italic
     rumus IPS/IPK -> ASCII); rapatkan spasi ganda; buang baris kosong/whitespace.
 R5  Reflow: gabungkan baris pecahan menjadi kalimat utuh; gabungkan penanda list yatim ("1." / "a."
     sendirian) dengan teks sesudahnya; sambung kata ber-tanda-hubung di akhir baris; rapatkan judul
     berspasi huruf ("T u j u a n" -> "Tujuan").
 R6  Struktur Markdown: BAGIAN = "##", BAB = "###", Pasal = "#### Pasal N — Judul", ayat = "1.",
     huruf = "   a." (sub-list).
 R7  Rekonstruksi tabel menjadi tabel Markdown sesuai visual PDF (7 tabel utama + 1 tabel tambahan
     jadwal 2020 Ps 10 yang teksnya terlempar ke dalam Ps 11). Rumus IP/IPK ditulis ulang satu baris.
 R8  TIDAK memperbaiki salah ketik/isi dokumen sumber. Hanya perbaikan tata letak.
"""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXT = ROOT / "data" / "extracted"
CLEAN = ROOT / "data" / "clean"
OUT = ROOT / "outputs"

# --------------------------------------------------------------------------------------------
# R1: halaman badan teks yang dipertahankan (1-based, inklusif)
# --------------------------------------------------------------------------------------------
KEEP_PAGES = {"2020": range(14, 44), "2025": range(6, 33)}
DROPPED = {
    "2020": "1 (sampul, scan), 2-6 (Visi-Misi), 7 (Berita Acara Senat, scan), 8 (daftar hadir, scan), "
            "9-10 (SK, scan -> diganti transkripsi), 11-13 (Daftar Isi)",
    "2025": "1-2 (SK, scan -> diganti transkripsi), 3 (sampul, scan), 4-5 (Daftar Isi), "
            "33 (Pasal 46, scan -> diganti transkripsi)",
}

HEADER_RE = [re.compile(r"^\d{1,3}\s*/\s*\d{1,3}$"),                       # 2020: "12 / 30"
             re.compile(r"^\d{1,3}\s*\|\s*P\s*e\s*r\s*a\s*t\s*u\s*r\s*a\s*n")]  # 2025

# --------------------------------------------------------------------------------------------
# R2: transkripsi manual halaman scan (diverifikasi visual, lihat log)
# --------------------------------------------------------------------------------------------
SK_2020 = """## Keputusan Direktur Politeknik Negeri Cilacap Nomor 334/PL.43/HK.02/2020

KEMENTERIAN PENDIDIKAN DAN KEBUDAYAAN
POLITEKNIK NEGERI CILACAP
Jalan Dr. Soetomo No. 1, Sidakaya-CILACAP 53212 Jawa Tengah
Telepone: (0282) 533329, Fax: (0282) 537992
www.pnc.ac.id, Email: sekretariat@pnc.ac.id

KEPUTUSAN DIREKTUR POLITEKNIK NEGERI CILACAP
NOMOR : 334/PL.43/HK.02/2020
TENTANG
PEMBERLAKUAN PERATURAN AKADEMIK POLITEKNIK NEGERI CILACAP

DIREKTUR POLITEKNIK NEGERI CILACAP

Menimbang :
   a. bahwa untuk meningkatkan ketertiban kegiatan akademik perlu diadakan revisi Peraturan Akademik Politeknik Negeri Cilacap;
   b. bahwa terdapat perubahan Peraturan Akademik dan sudah mendapat persetujuan dari Senat Politeknik Negeri Cilacap, berdasarkan berita acara pertimbangan/persetujuan senat tentang Peraturan Akademik Politeknik Negeri Cilacap tanggal 21 Oktober 2020.
   c. bahwa sehubungan dengan butir – butir tersebut di atas perlu diterbitkan keputusan Direktur Politeknik Negeri Cilacap.

Mengingat :
   1. Undang – undang Republik Indonesia Nomor 12 Tahun 2012 tentang Pendidikan Tinggi;
   2. Peraturan pemerintah Nomor 4 tahun 2014 tentang penyelenggaraan Pendidikan Tinggi dan pengelolaan Perguruan Tinggi;
   3. Peraturan Menteri Pendidikan dan Kebudayaan Nomor 102 tahun 2014 tentang Pendirian, Organisasi dan Tata Kerja Politeknik Negeri Cilacap;
   4. Peraturan Menteri Riset,Teknologi dan Pendidikan Tinggi Nomor 44 tahun 2015 tentang Standar Nasional Pendidikan Tinggi;
   5. Peraturan Menteri Pendidikan Dan Kebudayaan Republik Indonesia Nomor 25 Tahun 2020 tentang Standar Satuan Biaya Operasional Pendidikan Tinggi pada Perguruan Tinggi Negeri Di Lingkungan Kementerian Pendidikan Dan Kebudayaan.

MEMUTUSKAN

Menetapkan : KEPUTUSAN DIREKTUR POLITEKNIK NEGERI CILACAP TENTANG PEMBERLAKUAN PERATURAN AKADEMIK POLITEKNIK NEGERI CILACAP

Kesatu : Peraturan Akademik Politeknik Negeri Cilacap menjadi suatu norma yang digunakan sebagai pedoman dalam mengatur dan menetapkan hak serta kewajiban peserta didik dalam mengikuti kegiatan akademik di Politeknik Negeri Cilacap

Kedua : Peraturan Akademik ini terdapat beberapa perubahan dalam pasal sebagai berikut :
   a. Pasal 5 ayat 1 dan 3 tentang penyebutan Diploma Empat disamakan dengan Permendikbud No. 25 Tahun 2020 yaitu Diploma Empat atau Sarjana Terapan.
   b. Pasal 11 tentang Cuti, terdapat penambahan " minimal pengambilan Cuti dapat dilaksanakan setiap semester dalam satu tahun"
   c. Pasal 12 Ayat 1 terdapat tambahan " membayar UKT secara penuh sesuai jadwal pembayaran semester yang telah di tentukan "

Ketiga : Peraturan Akademik Politeknik Negeri Cilacap berlaku terhitung mulai saat ditetapkan untuk seluruh mahasiswa Politeknik Negeri Cilacap;

Keempat : Peraturan Akademik Politeknik Negeri Cilacap diberikan kepada setiap mahasiswa, tenaga pengajar serta unit kerja yang berkepentingan dalam pelaksanaan proses belajar mengajar di Politeknik Negeri Cilacap untuk dibaca, dipahami serta dilaksanakan.

Kelima : Keputusan Direktur ini mulai berlaku pada tanggal ditetapkan.

Ditetapkan di Cilacap
Pada tanggal 26 November 2020
DIREKTUR POLITEKNIK NEGERI CILACAP
ARIS TJAHYANTO
NIP 196503101991021001
"""

SK_2025 = """## Keputusan Direktur Politeknik Negeri Cilacap Nomor 206/PL43/HK.03.01/2025

KEMENTERIAN PENDIDIKAN TINGGI, SAINS, DAN TEKNOLOGI
POLITEKNIK NEGERI CILACAP
Jalan Dr. Soetomo No. 1, Sidakaya - Cilacap 53212 Jawa Tengah
Telepon: (0282) 533329, Fax: (0282) 537992
www.pnc.ac.id, Email: sekretariat@pnc.ac.id

KEPUTUSAN DIREKTUR POLITEKNIK NEGERI CILACAP
NOMOR : 206/PL43/HK.03.01/2025
TENTANG
PEMBERLAKUAN PERATURAN AKADEMIK TAHUN 2025 POLITEKNIK NEGERI CILACAP

DIREKTUR POLITEKNIK NEGERI CILACAP

Menimbang :
   a. bahwa untuk meningkatkan ketertiban kegiatan akademik perlu diadakan revisi Peraturan Akademik Politeknik Negeri Cilacap;
   b. bahwa terdapat perubahan Peraturan Akademik dan sudah mendapat persetujuan dari Senat Politeknik Negeri Cilacap,
   c. bahwa sehubungan dengan butir – butir tersebut di atas perlu diterbitkan keputusan Direktur Politeknik Negeri Cilacap.

Mengingat :
   1. Undang – undang Republik Indonesia Nomor 12 Tahun 2012 tentang Pendidikan Tinggi;
   2. Peraturan pemerintah Nomor 4 tahun 2014 tentang penyelenggaraan Pendidikan Tinggi dan pengelolaan Perguruan Tinggi;
   3. Peraturan Menteri Pendidikan dan Kebudayaan Riset dan Teknologi Nomor 53 Tahun 2023 tentang Penjaminan Mutu Pendidikan Tinggi;
   4. Peraturan Menteri Pendidikan, Kebudayaan, Riset dan Teknologi Nomor 52 Tahun 2024 tentang Organisasi dan Tatat Kerja Politeknik Negeri Cilacap.

MEMUTUSKAN

Menetapkan : KEPUTUSAN DIREKTUR POLITEKNIK NEGERI CILACAP TENTANG PEMBERLAKUAN PERATURAN AKADEMIK TAHUN 2025 POLITEKNIK NEGERI CILACAP

Kesatu : Peraturan Akademik Politeknik Negeri Cilacap menjadi suatu norma yang digunakan sebagai pedoman dalam mengatur dan menetapkan hak serta kewajiban peserta didik dalam mengikuti kegiatan akademik di Politeknik Negeri Cilacap.

Kedua : Peraturan Akademik Politeknik Negeri Cilacap berlaku terhitung mulai saat ditetapkan untuk seluruh mahasiswa Politeknik Negeri Cilacap.

Ketiga : Peraturan Akademik Politeknik Negeri Cilacap diberikan kepada setiap mahasiswa, tenaga pengajar serta unit kerja yang berkepentingan dalam pelaksanaan proses belajar mengajar di Politeknik Negeri Cilacap untuk dibaca, dipahami serta dilaksanakan.

Keempat : Keputusan Direktur ini mulai berlaku pada tanggal ditetapkan, dengan ketentuan peraturan akademik sebelumnyan dinyatakan tidak berlaku.

Ditetapkan di Cilacap
Pada tanggal 10 Juni 2025
DIREKTUR POLITEKNIK NEGERI CILACAP
RIYADI PURWANTO
"""

PASAL46_2025 = """## BAGIAN KEEMPAT — PENUTUP

#### Pasal 46 — Penutup

1. Pelaksanaan Peraturan Akademik adalah tanggung jawab dari Direktur.
2. Dalam hal-hal yang masih meragukan, Direktur setelah berkonsultasi dengan unit terkait berhak memutuskan arti pasal dan ayat yang tercantum dalam Peraturan Akademik.
3. Ketentuan – ketentuan lain yang belum diatur dalam Peraturan Akademik ini dapat diatur dalam peraturan tersendiri.
4. Peraturan Akademik ini berlaku mulai tanggal ditetapkan.

Ditetapkan di Cilacap
Pada tanggal 10 Juni 2025
DIREKTUR,
RIYADI PURWANTO
NIP 198503182019031013
"""

TRANSCRIPTION_NOTES = [
    "SK 2020 (hlm 9-10): angka nomor SK '334' ditulis tangan; tanggal '26' ditulis tangan. Keduanya terbaca jelas.",
    "SK 2020: label diktum 'Ketiga' di sumber tanpa titik dua (':'); ditulis seragam 'Ketiga :' (hanya tata letak).",
    "SK 2020: ejaan sumber dipertahankan: 'Telepone', 'Riset,Teknologi', 'di tentukan', tanda kutip tidak seimbang di diktum Kedua butir b/c.",
    "SK 2025 (hlm 1-2): angka nomor SK '206' dan tanggal '10' ditulis tangan; terbaca jelas. SK 2025 tidak mencantumkan NIP.",
    "SK 2025: salah ketik sumber dipertahankan: 'Tatat Kerja' (Mengingat 4), 'sebelumnyan' (diktum Keempat), Menimbang b diakhiri koma.",
    "Pasal 46 2025 (hlm 33): digit pertama NIP tertutup stempel; dibaca '1' (format NIP diawali tanggal lahir 19850318).",
]

# --------------------------------------------------------------------------------------------
# R7: tabel & rumus hasil rekonstruksi (diverifikasi visual terhadap PDF)
# Setiap entri: (anchor, start_line, end_spec, replacement). end_spec = ("incl", teks) atau ("before", teks).
# Penanda baris dicocokkan pada baris yang sudah di-strip dan dirapatkan spasinya.
# --------------------------------------------------------------------------------------------
T2020_PS10 = """Hari Senin s.d Kamis:

| Teori - Praktek | |
|---|---|
| 07.30 - 08.20 | Jam Ke-1 |
| 08.20 - 09.10 | Jam Ke-2 |
| 09.10 – 09.25 | Istirahat |
| 09.25 - 10.15 | Jam Ke-3 |
| 10.20 - 11.10 | Jam Ke-4 |
| 11.15 - 12.05 | Jam Ke-5 |
| 12.05 – 13.00 | Istirahat |
| 13.00 - 13.50 | Jam Ke-6 |
| 13.50 - 14.40 | Jam Ke-7 |
| 14.40 - 15.30 | Jam Ke-8 |

Hari Jumat :

| Teori - Praktek | |
|---|---|
| 07.30 - 08.20 | Jam Ke-1 |
| 08.20 - 09.10 | Jam Ke-2 |
| 09.10 – 09.25 | Istirahat |
| 09.25 - 10.15 | Jam Ke-3 |
| 10.15 - 11.05 | Jam Ke-4 |
| 11.05 - 13.00 | Istirahat |
| 13.00 - 13.50 | Jam Ke-5 |
| 13.50 - 14.40 | Jam Ke-6 |
| 14.40 - 15.30 | Jam Ke-7 |"""

T2020_PS15 = """| Nilai | Huruf Mutu | Angka | Sebutan |
|---|---|---|---|
| 80-100 | A | 4,00 | Sangat Memuaskan |
| 75-79,9 | AB | 3,5 | Istimewa |
| 65-74,9 | B | 3,00 | Baik |
| 60-64,9 | BC | 2,5 | Cukup Baik |
| 50-59,9 | C | 2,00 | Cukup |
| 40-49,9 | D | 1 | Kurang |
| <40 | E | 0 | Gagal |"""

F2020_PS16 = """   IP = ∑ (sks x Angka Mutu) / ∑ sks
   IP dihitung pada semester yang sedang berjalan.
   IPK = ∑ (sks x Angka Mutu) / ∑ sks
   IPK dihitung kumulatif dari awal semester sampai semester yang berjalan."""

T2020_PS17 = """| Status Kelulusan | Kriteria |
|---|---|
| Lulus | IPS ≥ 2,00 dan Jumlah sks nilai D ≤ 4 dan Tidak memiliki nilai E |
| Lulus Percobaan | • IPS ≥ 2,00 dan Jumlah sks nilai D > 4 dan Tidak memiliki nilai E **atau** • 1,75 ≤ IPS dan/atau IPS < 2,00 dan Jumlah sks nilai D ≤ 8 dan Tidak memiliki nilai E |
| Tidak Lulus | • IPS < 1,75 atau • Jumlah sks nilai D > 8 atau • Status percobaan 2x berturut-turut atau • Memiliki nilai E |"""

T2020_PS20 = """| Waktu tempuh studi (tahun) | IPK 3,51 sd. 4,00 | IPK 3,01 sd. 3,50 | IPK 2,76 sd. 3,00 |
|---|---|---|---|
| t = 3 | Dengan Pujian (Cumlaude) | Sangat Memuaskan | Memuaskan |
| 3 < t < = 4 (D ≤ 2 SKS) | Sangat Memuaskan ⟷ (sel gabungan 2 kolom) | Sangat Memuaskan ⟷ (sel gabungan 2 kolom) | Memuaskan |
| 3 < t < = 4 (D ≤ 4 SKS) | Memuaskan ⟷ (sel gabungan 3 kolom) | Memuaskan ⟷ (sel gabungan 3 kolom) | Memuaskan ⟷ (sel gabungan 3 kolom) |

Keterangan :
t : Waktu tempuh studi
IPK : Indeks Prestasi Kumulatif"""

T2020_PS49 = """| Ketidakhadiran | Sanksi | Keterangan |
|---|---|---|
| Tidak hadir tanpa izin ≥ 10 jam atau | Surat Peringatan I | Masa berlaku 3 bulan, jika melakukan kesalahan yang sama akan mendapatkan SP 2 |
| Tidak hadir tanpa izin ≥ 20 jam | Surat Peringatan II | Masa berlaku 6 bulan, jika melakukan kesalahan yang sama akan mendapatkan SP3 |
| Tidak hadir tanpa izin ≥ 30 jam | Surat Peringatan III | Masa berlaku 9 bulan, jika melakukan kesalahan yang sama akan mendapatkan DO |
| Tidak hadir tanpa izin ≥ 38 jam | Surat pemberhentian/ dikeluarkan dari Politeknik | Drop Out |
| Tidak hadir berturut-turut selama tiga hari tanpa ijin | Surat pemberhentian/ dikeluarkan dari Politeknik | Drop Out |

(Tabel asli tidak memiliki baris judul; judul kolom "Ketidakhadiran | Sanksi | Keterangan" ditambahkan untuk format Markdown.)"""

T2025_PS26 = """| Nilai | Huruf Mutu | Angka | Sebutan |
|---|---|---|---|
| 80-100 | A | 4,00 | Istimewa |
| 75-79,9 | AB | 3,50 | Sangat Baik |
| 65-74,9 | B | 3,00 | Baik |
| 60-64,9 | BC | 2,50 | Cukup Baik |
| 50-59,9 | C | 2,00 | Cukup |
| 40-49,9 | D | 1,00 | Kurang |
| <40 | E | 0,00 | Gagal |"""

F2025_PS27 = """   IPS = ∑(SKS pada semester berjalan x Angka Mutu) / ∑SKS pada semester berjalan
   IPS dihitung pada semester yang sedang berjalan.
   IPK = ∑(SKS Seluruh semester yang telah dijalani x Angka Mutu) / ∑SKS Seluruh semester yang telah dijalani
   IPK dihitung kumulatif dari awal semester sampai semester yang berjalan."""

T2025_PS28 = """| Status Kenaikan Tingkat | Kriteria |
|---|---|
| Lulus | IPS ≥ 2,00, Tidak memiliki nilai E, dan Tidak ada Nilai mata kuliah Pendidikan Agama atau, Kewarganegaraan atau, Pancasila atau, Bahasa Indonesia yang mendapat nilai D, dan Jumlah SKS nilai D pada mata kuliah inti Program Studi ≤ 3 SKS |
| Tidak Lulus | IPS < 2,00 atau, Memiliki nilai E atau, Nilai mata kuliah Pendidikan Agama atau, Kewarganegaraan atau, Pancasila atau, Bahasa Indonesia mendapat nilai D atau, Tugas akhir belum diselesaikan berdasarkan ketentuan pada program studi melebihi masa tempuh kurikulum. |"""

T2025_PS30 = """| Masa Studi (tahun) | IPK 3,51 sd.4,00 | IPK 3,01 sd.,50 | IPK 2,76 sd.3,00 | IPK <= 2,75 |
|---|---|---|---|---|
| Tepat Waktu, yaitu: Diploma Tiga = 3 tahun; Sarjana Terapan = 4 tahun | Dengan Pujian (Cumlaude) | Sangat Memuaskan | Memuaskan | Lulus |
| Diploma Tiga: 3 th < masa studi ≤ 6 th; Sarjana Terapan: 4 th < masa studi ≤ 8th | Sangat Memuaskan ⟷ (sel gabungan 2 kolom) | Sangat Memuaskan ⟷ (sel gabungan 2 kolom) | Memuaskan | Lulus |"""

TABLES = {
    "2020": [
        ("Pasal 10", "Hari Senin s.d Kamis:", ("incl", "Hari Jumat :"), T2020_PS10, "T+ Ps 10 jadwal (tambahan)"),
        ("Pasal 11", "Teori - Praktek", ("incl", "14.40 - 15.30 Jam Ke-7"), None, "sisa teks jadwal Ps 10 yang terlempar ke Ps 11 (dihapus)"),
        ("Pasal 15", "Nilai", ("incl", "Gagal"), T2020_PS15, "T1 Ps 15 konversi nilai"),
        ("Pasal 16", "IP =", ("incl", "berjalan."), F2020_PS16, "Rumus IP/IPK Ps 16(4)"),
        ("Pasal 17", "Status Kelulusan Kriteria", ("incl", "Memiliki nilai E"), T2020_PS17, "T2 Ps 17 status kelulusan semester"),
        ("Pasal 20", "Waktu tempuh studi", ("before", "Pasal 21"), T2020_PS20, "T3 Ps 20 predikat yudisium"),
        ("Pasal 49", "Tidak hadir tanpa izin", ("before", "Pasal 50"), T2020_PS49, "T4 Ps 49 SP ketidakhadiran"),
    ],
    "2025": [
        ("Pasal 26", "Nilai", ("incl", "Gagal"), T2025_PS26, "T5 Ps 26 konversi nilai"),
        ("Pasal 27", "IPS=", ("incl", "IPK dihitung kumulatif dari awal semester sampai semester yang berjalan."),
         F2025_PS27, "Rumus IPS/IPK Ps 27(4)"),
        ("Pasal 28", "Status Kenaikan Tingkat", ("incl", "pada program studi melebihi masa tempuh kurikulum."),
         T2025_PS28, "T6 Ps 28 status kenaikan tingkat"),
        ("Pasal 30", "Masa Studi", ("before", "Pasal 31"), T2025_PS30, "T7 Ps 30(12) predikat kelulusan"),
    ],
}

SOURCE_TYPOS = [
    "2020 Ps 15 tabel: sebutan A = 'Sangat Memuaskan' dan AB = 'Istimewa' (urutan tertukar) — DIPERTAHANKAN.",
    "2020 Ps 15 tabel: bobot ditulis '3,5', '2,5', '1', '0' (tidak seragam 2 desimal) — DIPERTAHANKAN.",
    "2025 Ps 30(12) tabel: rentang IPK '3,01 sd.,50' (seharusnya 3,01 sd. 3,50) — DIPERTAHANKAN.",
    "2020 Ps 17(3) tabel: kriteria '1,75 ≤ IPS dan/atau IPS < 2,00' — DIPERTAHANKAN.",
    "2020 Ps 20(7) tabel: notasi '3 < t < = 4' — DIPERTAHANKAN.",
    "2020 Ps 49(1): butir 'b. … tugas kompensasi' terpotong menjadi 'c. pada waktu yang telah ditentukan;' (kesalahan penomoran di sumber) — DIPERTAHANKAN.",
    "2020: ejaan 'Indeksi Prestasi' (Ps 16), 'Organsasi' (judul Ps 30), 'penuruan' (Ps 12) — DIPERTAHANKAN.",
    "2025 Ps 1 butir 40: 'memperbaikai' — DIPERTAHANKAN.",
    "2020 Ps 57 / tanda tangan: tanggal penetapan di badan teks kosong ('Pada tanggal November 2020') — DIPERTAHANKAN; tanggal 26 November 2020 hanya ada di SK.",
]

# Perbaikan tata letak spesifik (bukan perbaikan isi): (versi, teks_lama, teks_baru, alasan)
LAYOUT_FIXUPS = [
    ("2020", "program diploma tiga, Mahasiswa membayar paling tinggi",
     "program diploma tiga,\n   Mahasiswa membayar paling tinggi",
     "Ps 12(3): kalimat penutup ayat 3 terbaca sebagai lanjutan huruf b; dipisah sebagai lanjutan ayat 3."),
    ("2020", "Nilai Lain : 20 - 40%. Total keseluruhan", "Nilai Lain : 20 - 40%.\n   Total keseluruhan",
     "Ps 15(1): kalimat 'Total keseluruhan …' dipisah dari butir 'Nilai Lain' (lanjutan ayat 1)."),
    ("2025", "Nilai Lain-lain : 20 - 50% Total keseluruhan", "Nilai Lain-lain : 20 - 50%\n   Total keseluruhan",
     "Ps 26(1): kalimat 'Total keseluruhan …' dipisah dari huruf c (lanjutan ayat 1)."),
]

# --------------------------------------------------------------------------------------------
AYAT_RE = re.compile(r"^(\d{1,2})\.\s*(.*)$")
HURUF_RE = re.compile(r"^([a-z])\.\s*(.*)$")
DASH_RE = re.compile(r"^-\s+(.*)$")
BAGIAN_RE = re.compile(r"^BAGIAN\s+(KESATU|KEDUA|KETIGA|KEEMPAT)$")
BAB_RE = re.compile(r"^BAB\s+([IVX]+)$")
PASAL_RE = re.compile(r"^Pasal\s+(\d+)$")
SPACED_RE = re.compile(r"^(?:\S ){2,}\S$")


def norm_line(s: str, stats: dict) -> str:
    n_pua = sum(1 for ch in s if 0xE000 <= ord(ch) <= 0xF8FF)
    stats["pua_removed"] += n_pua
    s = "".join(ch for ch in s if not 0xE000 <= ord(ch) <= 0xF8FF)
    s2 = unicodedata.normalize("NFKC", s)
    if s2 != s:
        stats["nfkc_changed_lines"] += 1
    s = re.sub(r"\s+", " ", s2).strip()
    if SPACED_RE.match(s):
        s = s.replace(" ", "")
        stats["letter_spaced_fixed"] += 1
    return s


def load_lines(year: str, stats: dict) -> list[str]:
    pages = (EXT / f"raw_{year}.txt").read_text(encoding="utf-8").split("\f")
    lines = []
    for pno in KEEP_PAGES[year]:
        page_lines = [norm_line(l, stats) for l in pages[pno - 1].splitlines()]
        page_lines = [l for l in page_lines if l]
        if page_lines and any(h.match(page_lines[0]) for h in HEADER_RE):
            page_lines = page_lines[1:]
            stats["headers_removed"] += 1
        lines.extend(page_lines)
    return lines


def replace_tables(lines: list[str], year: str, stats: dict) -> tuple[list[str], dict]:
    placeholders = {}
    for i, (anchor, start, (mode, end), repl, label) in enumerate(TABLES[year]):
        a = lines.index(anchor)
        s = next(k for k in range(a, len(lines)) if lines[k] == start)
        e = next(k for k in range(s, len(lines)) if lines[k] == end)
        if mode == "before":
            e -= 1
        stats["table_regions"].append(f"{label}: {e - s + 1} baris mentah diganti")
        token = f"<<BLOCK{i}>>"
        lines[s:e + 1] = [token] if repl is not None else []
        if repl is not None:
            placeholders[token] = repl
    return lines, placeholders


def reflow(lines: list[str], stats: dict) -> str:
    out: list[str] = []          # baris markdown
    cur: list | None = None      # [prefix, text] blok yang sedang dibangun
    i = 0
    signature = False

    def flush():
        nonlocal cur
        if cur is not None:
            out.append(cur[0] + cur[1])
            cur = None

    def append_text(t: str):
        if cur[1].endswith("-") and len(cur[1]) > 1 and cur[1][-2].isalpha():
            cur[1] += t
            stats["hyphen_joins"] += 1
        else:
            cur[1] = (cur[1] + " " + t).strip()
            stats["line_joins"] += 1

    while i < len(lines):
        ln = lines[i]
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        if signature:
            out.append(ln)
            i += 1
            continue
        if ln.startswith("<<BLOCK"):
            flush(); out += ["", ln, ""]; i += 1; continue
        if ln == "PERATURAN AKADEMIK":
            flush(); i += 1; continue           # judul dokumen diganti judul file
        if ln.startswith("Ditetapkan di"):
            flush(); out.append(""); signature = True; continue
        m = BAGIAN_RE.match(ln)
        if m:
            flush(); out += ["", f"## BAGIAN {m.group(1)} — {nxt}", ""]; i += 2; continue
        m = BAB_RE.match(ln)
        if m:
            flush(); out += ["", f"### BAB {m.group(1)} — {nxt}", ""]; i += 2; continue
        m = PASAL_RE.match(ln)
        if m:
            flush()
            title, j = nxt, i + 2
            if j < len(lines):
                cont = lines[j]
                if (len(cont.split()) <= 4 and not AYAT_RE.match(cont) and not HURUF_RE.match(cont)
                        and not cont.endswith((":", ".")) and not cont.startswith("<<")
                        and not PASAL_RE.match(cont)):
                    title += " " + cont
                    j += 1
            out += ["", f"#### Pasal {m.group(1)} — {title}", ""]
            i = j
            continue
        m = AYAT_RE.match(ln)
        if m:
            flush()
            cur = [f"{m.group(1)}. ", m.group(2)]
            if not m.group(2):
                stats["orphan_markers_merged"] += 1
            i += 1
            continue
        m = HURUF_RE.match(ln)
        if m:
            flush()
            cur = [f"   {m.group(1)}. ", m.group(2)]
            if not m.group(2):
                stats["orphan_markers_merged"] += 1
            i += 1
            continue
        m = DASH_RE.match(ln)
        if m:
            flush(); cur = ["   - ", m.group(1)]; i += 1; continue
        if cur is None:
            out.append("") if out and out[-1] != "" and not out[-1].startswith(("   ", "1", "2")) else None
            cur = ["", ln]
        else:
            append_text(ln)
        i += 1
    flush()
    md = "\n".join(out)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def build(year: str) -> tuple[str, dict]:
    stats = {"pua_removed": 0, "nfkc_changed_lines": 0, "letter_spaced_fixed": 0, "headers_removed": 0,
             "orphan_markers_merged": 0, "line_joins": 0, "hyphen_joins": 0, "table_regions": [],
             "fixups": []}
    lines = load_lines(year, stats)
    stats["raw_lines_kept"] = len(lines)
    lines, placeholders = replace_tables(lines, year, stats)
    body = reflow(lines, stats)
    for tok, repl in placeholders.items():
        body = body.replace(tok, repl)
    for y, old, new, why in LAYOUT_FIXUPS:
        if y == year:
            assert body.count(old) == 1, old
            body = body.replace(old, new)
            stats["fixups"].append(why)
    title = f"# Peraturan Akademik Politeknik Negeri Cilacap Tahun {year}\n\n"
    if year == "2020":
        md = title + SK_2020 + "\n---\n\n" + body
    else:
        md = title + SK_2025 + "\n---\n\n" + body.rstrip() + "\n\n" + PASAL46_2025
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md, stats


# --------------------------------------------------------------------------------------------
# Evidence pack (dikutip dari file clean, bukan ditulis ulang)
# --------------------------------------------------------------------------------------------
def pasal_index(md: str) -> dict[int, str]:
    idx = {}
    heads = list(re.finditer(r"^#{2,4} .*$", md, re.M))
    for k, h in enumerate(heads):
        m = re.match(r"^#### Pasal (\d+) — ", h.group(0))
        if m:
            end = heads[k + 1].start() if k + 1 < len(heads) else len(md)
            idx[int(m.group(1))] = md[h.start():end].strip()
    return idx


def sk_block(md: str) -> str:
    s = md.index("## Keputusan Direktur")
    return md[s:md.index("\n---\n", s)].strip()


def ayat(pasal_md: str, nums: list[int]) -> str:
    """Ambil ayat tertentu (beserta huruf/lanjutannya) dari satu pasal; ayat yang dilewati ditandai […]."""
    lines = pasal_md.splitlines()
    keep, on, skipped = [lines[0], ""], False, False
    for l in lines[1:]:
        m = re.match(r"^(\d+)\. ", l)
        if m:
            on = int(m.group(1)) in nums
            if not on:
                skipped = True
            elif skipped and len(keep) > 2:
                keep.append("[…]")
                skipped = False
        if on:
            keep.append(l)
    return "\n".join(keep).strip()


BEASISWA_SUMMARY = """**2020 Pasal 35–44 (BAB VI Kemahasiswaan) — Beasiswa. Seluruhnya TIDAK ADA di Peraturan Akademik 2025.**

Judul pasal: 35 Kesejahteraan Mahasiswa dengan Beasiswa · 36 Kriteria Pengajuan Beasiswa · 37 Maksud dan Tujuan Beasiswa · 38 Pemberi Beasiswa · 39 Jangka Waktu Pemberian Beasiswa · 40 Syarat Pengajuan Beasiswa · 41 Seleksi Penerima Beasiswa · 42 Surat Keputusan Beasiswa · 43 Kewajiban Penerima Beasiswa · 44 Penghentian Beasiswa.

Inti:
1. Beasiswa = bantuan mengikat/tidak mengikat bagi mahasiswa berpotensi akademik baik; pemberi: PNC, instansi pemerintah/swasta/asing, yayasan, perorangan (Ps 35, 38).
2. Kriteria pengajuan (satu atau lebih): berprestasi akademik tinggi, tidak ditunjang ekonomi yang memadai, aktif dalam kegiatan kemahasiswaan, atau kriteria lain dari pemberi beasiswa (Ps 36).
3. Syarat administratif: terdaftar aktif (KTM berlaku), tidak sedang cuti, tidak terkena sanksi, tidak menerima beasiswa/ikatan dinas lain pada periode sama (Ps 40).
4. Seleksi oleh tim yang dipimpin Wakil Direktur Bidang Kemahasiswaan, ditetapkan dengan SK Direktur (Ps 41–42).
5. Beasiswa dapat dipertimbangkan untuk dihentikan bila penerima melanggar peraturan/tata tertib, tidak terdaftar lagi, terbukti menerima beasiswa/ikatan dinas/tunjangan belajar lain, data permohonan tidak benar, atau mengambil cuti akademik (Ps 44)."""

PACK_GROUPS = [
    ("A. SK Direktur & Pasal Penutup", [("2020", "SK", None), ("2020", 57, None),
                                        ("2025", "SK", None), ("2025", 46, None)]),
    ("B. Jenjang, SKS, & Masa Studi", [("2020", 5, None), ("2025", 5, None)]),
    ("C. UKT/IPI & Cuti", [("2020", 11, None), ("2020", 12, None), ("2025", 6, None), ("2025", 24, None)]),
    ("D. Evaluasi Semester, Remidi, & DO", [("2020", 17, None), ("2020", 18, None),
                                            ("2025", 28, None), ("2025", 29, None)]),
    ("E. Nilai, Kelulusan, Predikat, Wisuda, SPM, TA, & Magang",
     [("2020", 15, None), ("2020", 19, None), ("2020", 20, None), ("2020", 21, None), ("2020", 22, None),
      ("2025", 20, [1, 9]), ("2025", 21, None), ("2025", 22, None), ("2025", 26, None), ("2025", 30, None),
      ("2025", 31, None), ("2025", 32, None), ("2025", 36, None)]),
    ("F. Disiplin, Sanksi, & Ketidakhadiran", [("2020", 45, None), ("2020", 49, None),
                                               ("2025", 13, None), ("2025", 14, None), ("2025", 18, None)]),
]


def token_coverage(year: str, clean_md: str) -> tuple[int, int]:
    """Uji kelengkapan: setiap token alfanumerik di teks mentah (halaman yang dipertahankan)
    harus muncul di file clean dengan frekuensi >= frekuensi mentah. Return (n_token_mentah, n_hilang)."""
    from collections import Counter
    tok = lambda t: Counter(w.lower() for w in re.findall(r"[A-Za-z0-9]+", t))
    dummy = {k: 0 for k in ("pua_removed", "nfkc_changed_lines", "letter_spaced_fixed", "headers_removed")}
    raw = tok("\n".join(load_lines(year, dummy)))
    return sum(raw.values()), sum((raw - tok(clean_md)).values())


def write_pack(clean: dict[str, str]) -> None:
    idx = {y: pasal_index(md) for y, md in clean.items()}
    parts = ["# Tahap 2A — Evidence Pack untuk Penyusunan Benchmark",
             "",
             "Semua kutipan disalin otomatis oleh `scripts/stage2_prepare_corpus.py` dari "
             "`data/clean/clean_2020.md` dan `data/clean/clean_2025.md` (bukan ditulis ulang). "
             "Teks SK Direktur dan Pasal 46 (2025) berasal dari transkripsi manual halaman scan. "
             "Salah ketik dokumen sumber sengaja dipertahankan (lihat `outputs/stage2_cleaning_log.md`).",
             ""]
    for gname, items in PACK_GROUPS:
        parts += ["", f"## {gname}", ""]
        for year, key, ayats in items:
            if key == "SK":
                label, text = f"[{year}] SK Direktur (transkripsi halaman scan)", sk_block(clean[year])
                text = text.replace("## Keputusan", "#### Keputusan", 1)
            else:
                text = idx[year][key] if ayats is None else ayat(idx[year][key], ayats)
                label = f"[{year}] Pasal {key}" + ("" if ayats is None else
                                                   " ayat " + " & ".join(f"({a})" for a in ayats))
            parts += [f"### {label}", "", text, ""]
    parts += ["", "## G. Topik yang Dihapus Total di 2025", "", BEASISWA_SUMMARY, ""]

    # Laporan verifikasi
    rows = []
    for y, md in clean.items():
        nums = sorted(idx[y])
        n_tok, n_miss = token_coverage(y, md)
        rows.append(f"| {y} | {len(md)} | {len(md.split())} | {len(nums)} | {nums[0]}–{nums[-1]} | "
                    f"{'ya' if nums == list(range(1, nums[-1] + 1)) else 'TIDAK'} | {n_miss} dari {n_tok} |")
    parts += ["", "## Laporan Verifikasi", "",
              "| Versi | Total karakter | Jumlah kata | Jumlah pasal | Rentang | Berurutan tanpa celah | Token mentah yang hilang di clean |",
              "|---|---|---|---|---|---|---|", *rows, "",
              "Kolom terakhir adalah uji kelengkapan otomatis: setiap token alfanumerik dari halaman badan teks "
              "mentah harus muncul di file clean (0 = tidak ada isi yang terbuang oleh pembersihan).",
              "",
              f"Selisih ukuran 2020 vs 2025 terutama karena 2025 memuat definisi tambahan (Ps 1 butir 32–41) dan "
              f"pasal baru, sedangkan Beasiswa (Ps 35–44) dihapus.",
              "",
              "**Verifikasi visual tabel.** Ketujuh tabel utama — 2020 Ps 15 (hlm PDF 24), Ps 17 (hlm 25), "
              "Ps 20 (hlm 27), Ps 49 (hlm 40); 2025 Ps 26 (hlm 23), Ps 28 (hlm 24), Ps 30 ayat 12 (hlm 26) — "
              "telah dicocokkan sel demi sel dengan render visual halaman PDF asli (150 dpi). Sel gabungan "
              "(2020 Ps 20; 2025 Ps 30(12)) ditandai \"⟷ (sel gabungan n kolom)\". Tabel tambahan jadwal 2020 "
              "Ps 10 (hlm 21) dan rumus IP/IPK (2020 hlm 25, 2025 hlm 24) juga diverifikasi visual. "
              "Transkripsi SK 2020 (hlm 9–10), SK 2025 (hlm 1–2), dan Pasal 46 2025 (hlm 33) dicek ulang "
              "pada render 150 dpi untuk angka nomor SK, tanggal, dan NIP.",
              ""]
    (OUT / "stage2_evidence_pack.md").write_text("\n".join(parts), encoding="utf-8")


def write_log(all_stats: dict[str, dict], clean: dict[str, str]) -> None:
    L = ["# Tahap 2A — Log Pembersihan Korpus", "",
         "Dihasilkan oleh `scripts/stage2_prepare_corpus.py`. Aturan R1–R8 didokumentasikan di docstring skrip.",
         ""]
    for y, st in all_stats.items():
        L += [f"## Versi {y}", "",
              f"- Halaman dibuang/diganti: {DROPPED[y]}",
              f"- Halaman badan teks dipertahankan: {KEEP_PAGES[y].start}–{KEEP_PAGES[y].stop - 1}",
              f"- Header/nomor halaman dihapus: {st['headers_removed']}",
              f"- Karakter Private-Use (Wingdings) dihapus: {st['pua_removed']}",
              f"- Baris yang berubah oleh normalisasi NFKC: {st['nfkc_changed_lines']}",
              f"- Judul berspasi huruf dirapatkan: {st['letter_spaced_fixed']}",
              f"- Penanda list yatim digabung: {st['orphan_markers_merged']}",
              f"- Penggabungan baris (reflow): {st['line_joins']}; sambungan tanda hubung: {st['hyphen_joins']}",
              f"- Baris mentah setelah buang halaman/header: {st['raw_lines_kept']}",
              f"- Panjang file clean: {len(clean[y]):,} karakter",
              "- Region tabel/rumus yang direkonstruksi:", *[f"  - {t}" for t in st["table_regions"]],
              "- Perbaikan tata letak spesifik:", *([f"  - {t}" for t in st["fixups"]] or ["  - (tidak ada)"]),
              ""]
    L += ["## Catatan Transkripsi Halaman Scan", "", *[f"- {t}" for t in TRANSCRIPTION_NOTES], "",
          "## Salah Ketik/Kejanggalan Sumber yang Sengaja DIPERTAHANKAN", "", *[f"- {t}" for t in SOURCE_TYPOS], "",
          "## Konvensi Tabel", "",
          "- Sel gabungan (merged cell) di PDF ditulis ulang di setiap kolom yang dicakupnya dengan penanda "
          "\"⟷ (sel gabungan n kolom)\" agar tidak ambigu bagi pembaca/model.",
          "- Kriteria bertingkat dalam satu sel (2020 Ps 17) ditulis dengan bullet \"•\" dalam satu sel.",
          "- Tabel SP 2020 Ps 49 tidak punya baris judul; judul kolom ditambahkan dan dicatat di bawah tabel.",
          ""]
    (OUT / "stage2_cleaning_log.md").write_text("\n".join(L), encoding="utf-8")


def main():
    CLEAN.mkdir(parents=True, exist_ok=True)
    clean, stats = {}, {}
    for y in ("2020", "2025"):
        clean[y], stats[y] = build(y)
        (CLEAN / f"clean_{y}.md").write_text(clean[y], encoding="utf-8")
    write_log(stats, clean)
    write_pack(clean)
    for y in clean:
        print(y, len(clean[y]), "chars;", len(pasal_index(clean[y])), "pasal")


if __name__ == "__main__":
    main()
