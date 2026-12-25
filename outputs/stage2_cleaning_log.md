# Tahap 2A — Log Pembersihan Korpus

Dihasilkan oleh `scripts/stage2_prepare_corpus.py`. Aturan R1–R8 didokumentasikan di docstring skrip.

## Versi 2020

- Halaman dibuang/diganti: 1 (sampul, scan), 2-6 (Visi-Misi), 7 (Berita Acara Senat, scan), 8 (daftar hadir, scan), 9-10 (SK, scan -> diganti transkripsi), 11-13 (Daftar Isi)
- Halaman badan teks dipertahankan: 14–43
- Header/nomor halaman dihapus: 30
- Karakter Private-Use (Wingdings) dihapus: 8
- Baris yang berubah oleh normalisasi NFKC: 0
- Judul berspasi huruf dirapatkan: 4
- Penanda list yatim digabung: 28
- Penggabungan baris (reflow): 550; sambungan tanda hubung: 8
- Baris mentah setelah buang halaman/header: 1150
- Panjang file clean: 44,169 karakter
- Region tabel/rumus yang direkonstruksi:
  - T+ Ps 10 jadwal (tambahan): 2 baris mentah diganti
  - sisa teks jadwal Ps 10 yang terlempar ke Ps 11 (dihapus): 21 baris mentah diganti
  - T1 Ps 15 konversi nilai: 33 baris mentah diganti
  - Rumus IP/IPK Ps 16(4): 8 baris mentah diganti
  - T2 Ps 17 status kelulusan semester: 17 baris mentah diganti
  - T3 Ps 20 predikat yudisium: 22 baris mentah diganti
  - T4 Ps 49 SP ketidakhadiran: 35 baris mentah diganti
- Perbaikan tata letak spesifik:
  - Ps 12(3): kalimat penutup ayat 3 terbaca sebagai lanjutan huruf b; dipisah sebagai lanjutan ayat 3.
  - Ps 15(1): kalimat 'Total keseluruhan …' dipisah dari butir 'Nilai Lain' (lanjutan ayat 1).

## Versi 2025

- Halaman dibuang/diganti: 1-2 (SK, scan -> diganti transkripsi), 3 (sampul, scan), 4-5 (Daftar Isi), 33 (Pasal 46, scan -> diganti transkripsi)
- Halaman badan teks dipertahankan: 6–32
- Header/nomor halaman dihapus: 27
- Karakter Private-Use (Wingdings) dihapus: 0
- Baris yang berubah oleh normalisasi NFKC: 6
- Judul berspasi huruf dirapatkan: 8
- Penanda list yatim digabung: 265
- Penggabungan baris (reflow): 587; sambungan tanda hubung: 1
- Baris mentah setelah buang halaman/header: 1129
- Panjang file clean: 50,215 karakter
- Region tabel/rumus yang direkonstruksi:
  - T5 Ps 26 konversi nilai: 32 baris mentah diganti
  - Rumus IPS/IPK Ps 27(4): 8 baris mentah diganti
  - T6 Ps 28 status kenaikan tingkat: 18 baris mentah diganti
  - T7 Ps 30(12) predikat kelulusan: 24 baris mentah diganti
- Perbaikan tata letak spesifik:
  - Ps 26(1): kalimat 'Total keseluruhan …' dipisah dari huruf c (lanjutan ayat 1).

## Catatan Transkripsi Halaman Scan

- SK 2020 (hlm 9-10): angka nomor SK '334' ditulis tangan; tanggal '26' ditulis tangan. Keduanya terbaca jelas.
- SK 2020: label diktum 'Ketiga' di sumber tanpa titik dua (':'); ditulis seragam 'Ketiga :' (hanya tata letak).
- SK 2020: ejaan sumber dipertahankan: 'Telepone', 'Riset,Teknologi', 'di tentukan', tanda kutip tidak seimbang di diktum Kedua butir b/c.
- SK 2025 (hlm 1-2): angka nomor SK '206' dan tanggal '10' ditulis tangan; terbaca jelas. SK 2025 tidak mencantumkan NIP.
- SK 2025: salah ketik sumber dipertahankan: 'Tatat Kerja' (Mengingat 4), 'sebelumnyan' (diktum Keempat), Menimbang b diakhiri koma.
- Pasal 46 2025 (hlm 33): digit pertama NIP tertutup stempel; dibaca '1' (format NIP diawali tanggal lahir 19850318).

## Salah Ketik/Kejanggalan Sumber yang Sengaja DIPERTAHANKAN

- 2020 Ps 15 tabel: sebutan A = 'Sangat Memuaskan' dan AB = 'Istimewa' (urutan tertukar) — DIPERTAHANKAN.
- 2020 Ps 15 tabel: bobot ditulis '3,5', '2,5', '1', '0' (tidak seragam 2 desimal) — DIPERTAHANKAN.
- 2025 Ps 30(12) tabel: rentang IPK '3,01 sd.,50' (seharusnya 3,01 sd. 3,50) — DIPERTAHANKAN.
- 2020 Ps 17(3) tabel: kriteria '1,75 ≤ IPS dan/atau IPS < 2,00' — DIPERTAHANKAN.
- 2020 Ps 20(7) tabel: notasi '3 < t < = 4' — DIPERTAHANKAN.
- 2020 Ps 49(1): butir 'b. … tugas kompensasi' terpotong menjadi 'c. pada waktu yang telah ditentukan;' (kesalahan penomoran di sumber) — DIPERTAHANKAN.
- 2020: ejaan 'Indeksi Prestasi' (Ps 16), 'Organsasi' (judul Ps 30), 'penuruan' (Ps 12) — DIPERTAHANKAN.
- 2025 Ps 1 butir 40: 'memperbaikai' — DIPERTAHANKAN.
- 2020 Ps 57 / tanda tangan: tanggal penetapan di badan teks kosong ('Pada tanggal November 2020') — DIPERTAHANKAN; tanggal 26 November 2020 hanya ada di SK.

## Konvensi Tabel

- Sel gabungan (merged cell) di PDF ditulis ulang di setiap kolom yang dicakupnya dengan penanda "⟷ (sel gabungan n kolom)" agar tidak ambigu bagi pembaca/model.
- Kriteria bertingkat dalam satu sel (2020 Ps 17) ditulis dengan bullet "•" dalam satu sel.
- Tabel SP 2020 Ps 49 tidak punya baris judul; judul kolom ditambahkan dan dicatat di bawah tabel.
