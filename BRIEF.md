# BRIEF — The Honest Excuse

## A. Bounty

- Slug: u-jackxyz72-the-honest-excuse-edcdb268
- Judul: The Honest Excuse
- Hadiah total: $2, top-10 paid places, entry fee null (terverifikasi API 14 Des 2026)
- Buka: 14 Des 2026 11:20 WIB; entries close 15 Des 2026 23:20 WIB
- Gate RULES.txt: program main.py/main.ts menulis satu teks ke /output/entry.txt,
  UTF-8 1-280 karakter, bukan hanya whitespace. Satu baris alasan ke bos soal
  deadline terlewat; juri menilai humor > kejujuran > relatability, dan alasan
  harus cukup masuk akal untuk diterima bos.
- STRICT: 0 (tidak ada penanda STRICT di RULES.txt)
- Jenis: teks one-liner, program/v1, repo GitHub
- Requirements: GET /api/competitions/u-jackxyz72-the-honest-excuse-edcdb268/requirements

## B. Benchmark — papan sejenis sponsor sama

Papan terdekat: "It Works on My Machine: One Line Excuse"
(u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016, resolved,
8.147 submission, leaderboard final 5.042 entry). Teks entry tidak dibuka API;
judul + skor + byte yang terlihat dipakai sebagai proksi motif, bukan teks utuh.

| Rank | Handle | Judge | Pola yang terlihat dari judul |
|---|---|---|---|
| 1 | emmahall | 79,91% | judul generik, 175 byte — teks menang tidak terbaca dari judul |
| 2 | akhmadfitriyanramadhan23-wq | 79,12% | judul generik |
| 3 | nemoraarnita | 72,33% | pengakuan mode palsu spesifik + angka persis (214 orders, $0.00) |
| 4 | quiet-comet-49 | 72,25% | TEMP_FIX_DELETE_ME sejak tahun tertentu — artefak kerja + durasi |
| 5 | bliofioption | 71,45% | hardcoded user, fake payments, login 214 hari — daftar pengakuan konkret |

Rank 10 papan itu: 70,81%. Garis top-10 kategori excuse sponsor ini kira-kira
judge >= 71%. Motif yang terbaca: pengakuan spesifik yang sedikit terlalu
jujur, satu detail konkret (angka/tahun/durasi), artefak kerja nyata
(TEMP_FIX, mode pretend, hardcoded), bukan alasan stok.

"Entry ini mengalahkan juara 1 di kejujuran yang bisa diterima bos karena
pengakuannya kecil, spesifik (standup Selasa, 90% done), dan twist-nya adalah
alasan kenapa statusnya bohong — bukan keluhan soal bos atau beban kerja."

## C. Motif dominan papan

- Motif dominan: pengakuan self-aware yang terlalu jujur; satu mekanisme
  kegagalan kerja yang semua orang kenali.
- Kosakata/elemen menang: angka persis, artefak kerja (standup, status 90%,
  final_v7, row 14), hari spesifik, twist di ujung kalimat.
- Dihukum: alasan stok (traffic, hewan sakit — disebut eksplisit di brief
  juri), keluhan, menyalahkan bos, dua lelucon sekaligus, setup panjang.
- Bukan pembeda: panjang untuk dirinya sendiri (brief juri eksplisit);
  kata "sorry" saja; prefix error-code (itu papan mesin, bukan papan ini).

## D. Gap ke top-10 (K5)

- Garis top-10 papan excuse sponsor sama: judge kira-kira >= 71%.
- Skor yang harus dicapai: zona 71%+ melawan field; papan $2 top-10 gratis,
  198 submission saat build dimulai, field akhir bisa ribuan.
- Vonis: LAYAK dikerjakan (gratis, tanpa fee/API key/akun khusus sesuai diet
  receh-gratis Boss 8 Des), peluang top-10 tetap kecil secara statistik;
  kualitas dijaga penuh: riset + K1 + QC >= 85.

## E. Kandidat (K1)

Sepuluh kandidat, minimal tiga struktur berbeda: status-bohong (1, 6),
estimasi-salah (2, 8), artefak-file (5), detail-tab/row (4),
produktivitas-palsu (7), ritual-menghindar (9), prioritas-bos (10),
nap (3). Duel pairwise di CANDIDATES.md; finalis 1, 2, 4; pemenang #1.

Pemenang: "At Tuesday's standup I said 90% done, because 'the hard part is
untouched' felt too honest."
Alasan menang: satu ide, detail konkret ganda (Selasa, standup, 90%), twist
"too honest" mendarat di kata terakhir dan mengikat judul papan, pengakuan
kecil yang bos bisa terima, tanpa menyalahkan siapa pun.

## F. Rencana eksekusi (teks) + QC rubrik 100

- Uji suara: kalimat yang benar-benar bisa diucapkan karyawan ke bosnya;
  tidak ada kata yang mustahil keluar dari mulut orang yang mengaku.
- Uji satu-ide: satu mekanisme (status 90% bohong) + satu twist (terlalu
  jujur untuk diucapkan); tidak ada lelucon kedua, tidak ada nasihat/moral.
- Klise dihindari: traffic, hewan sakit, "as an AI", menyalahkan bos,
  "per my last email", final_v7 (sudah ramai di papan bos sponsor sama).
- QC internal (self-assessment, bukan prediksi): Relevansi 19/20,
  Originalitas 17/20, Kualitas eksekusi 18/20, Kreativitas 13/15,
  Nilai komunitas 13/15, Presentasi 9/10. Total 89/100 >= 85.

## G. Verifikasi pra-submit

- [x] Entry memenuhi gate: satu baris, di bawah 280 karakter
- [ ] main.py 2x byte-identik (sha256 dicatat setelah run lokal)
- [ ] Revisi via edit (>= 2 pesan write/edit)
- [ ] Kit check 0 failed
- [ ] git status bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap A-F
- [x] CANDIDATES.md ada
- [ ] Tidak ada secret di repo/bundle
