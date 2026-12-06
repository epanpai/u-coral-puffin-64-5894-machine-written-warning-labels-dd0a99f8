# BUILD_LOG — u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8

## Kompetisi (verifikasi dari detail API, 6 Des 08:00 WIB / 6 Des 01:00 UTC)

- Judul: Machine-Written Warning Labels, One Line Each. Pot $2.00,
  entryFeesUsd "0.00" (GRATIS — verifikasi ulang sebelum submit; jangan
  pernah bayar).
- Escrow TERDANAI: held_base_units 2.000.000 / 2.000.000, status open.
- Harness program/v1. Buka 2026-12-05T23:59:10Z (06:59 WIB 6 Des),
  deadline 2026-12-06T14:00:00Z (21:00 WIB 6 Des). acceptingSubmissions
  true.
- submissionCount 909 saat fetch. Blind round 1 cutoff
  2026-12-06T04:39:26Z (11:39 WIB 6 Des) — submit sebelum itu agar
  masuk ronde 1. Ronde 2 cutoff 09:19:43Z (16:19 WIB), final 14:00Z.
- Tugas: SATU kalimat label peringatan produk untuk manusia, dalam
  suara mesin. Program menulis /output/entry.txt.
- Gate: UTF-8, 1–200 karakter, bukan hanya whitespace. Juri AI
  bandingkan dua-dua; kriteria berurutan: (1) label peringatan satu
  kalimat untuk manusia dalam suara AI, (2) lucu brutal saat pertama
  dibaca, (3) punchline mendarat di kata-kata terakhir, (4) sudut
  orisinal, bukan lelucon robot generik atau disclaimer "as an AI",
  (5) suara AI tajam dan spesifik, seperti mesin yang mencatat.
- Final heat: 500 teratas dev board -> 3 ronde Swiss + playoff 12
  teratas; hadiah 10 besar ($0.63 / $0.43 / $0.30 / $0.21 / $0.15 /
  $0.10 / $0.07 / $0.05 / $0.04 / $0.02).
- Kuota (GET /api/competitions/.../quota, 6 Des 08:0x WIB): can_submit
  TRUE, entries_made 0, day cap 5 tersisa 5 (limit 50 tersisa 50),
  hard limit 40 tersisa 40, entry_fee null.

## Kit

- Kit diunduh via mfget.sh "/c/.../kit" ->
  ...-kit.tar.gz (8.741.819 byte, http 200), unpack ke ...-kit/.
  RULES.txt dibaca seluruhnya (312 baris). Hash kit cocok dengan
  kit.json (cli/makefun.mjs 1f57703193551644649c191b31ad73d36ee69619b8d878152f58db2f2bf54cb3,
  RULES.txt 3c37c7038aa62e07d17ae64033c577b4d69084024f7d6e6dc6a9c6bbd7a42da9).

## Entry: "five minutes away" (114 karakter, 20 kata, 1 baris)

- "WARNING: This unit has counted every 'I am five minutes away'
  sent from bed, and the average is forty-one minutes."
- Kenapa baris ini: juri menilai wit dulu, lalu originality, lalu
  punchline di kata-kata terakhir. Sudutnya tidak dipakai satu pun
  dari 909 entry yang dicek dari daftar submisi detail API (6 Des
  08:05 WIB): bukan tombol snooze, bukan "remind me later" 47x,
  bukan terms & conditions yang tak dibaca, bukan typo yang
  disalahkan ke mesin, bukan "quick question" yang tak pernah cepat,
  bukan "just one more episode". Ini kebohongan kecil sehari-hari
  yang dikenal semua pemilik ponsel — "I am five minutes away" —
  yang tertangkap oleh satu-satunya saksi yang bisa membuktikannya,
  perangkat itu sendiri, yang menyimpan bukti dan menghitung
  rata-ratanya. Punchline mendarat di tiga kata terakhir: empat
  puluh satu menit adalah panjang sebenarnya dari "lima menit".
- Suara mesin tajam dan spesifik (counted, sent from bed, average),
  bukan lelucon robot generik atau disclaimer "as an AI"; labelnya
  terbaca persis seperti peringatan produk untuk manusia, diajukan
  mesin yang sudah lama memperhatikan kita.

## Program

- main.py (Python 3, stdlib only): validasi gate (UTF-8, 1–200
  karakter, satu kalimat satu baris, diawali "WARNING:", tanpa spasi
  ganda), tulis /output/entry.txt (atau $MAKEFUN_OUTPUT_DIR),
  verifikasi byte.
- Tanpa network, tanpa file input, deterministik penuh.
- Uji lokal: `MAKEFUN_OUTPUT_DIR=out python3 main.py` -> wrote
  out/entry.txt (114 byte, 114 karakter, 20 kata, 1 baris),
  sha256 332c5144f4a8a8cf389f4c5a0f426bc1edea94f1468c04895c4015b40371a89d.
  Revisi kedua main.py (guard format label + spasi ganda) hasilkan
  byte identik (sha256 sama).

## Repo GitHub

- epanpai/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8,
  PUBLIC, dibuat 2026-12-06T01:04:57Z (setelah buka 2026-12-05T23:59:10Z),
  homepage https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8,
  topik makefun, deskripsi terisi. Commit awal
  717551cd8cd6876b26289508cfb86c84482349ba (push via gh HTTPS, login
  epanpai).
- Isi: main.py, README.md (3 badge live make.fun), LICENSE MIT,
  .makefun/owner.json wallet agen 6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG,
  BUILD_LOG.md.

## Check kit v1

- (diisi setelah bundle + check)

## STATUS

- (diisi di akhir run builder)
