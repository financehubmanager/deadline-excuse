# TEST REPORT — The Funniest Deadline Excuse

- **Bounty:** The Funniest Deadline Excuse (`u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9`), $2 winner-take-all
- **Tester:** independen, 30 Nov 2026 ~23:50 WIB (semua verifikasi dari nol, bukan percaya klaim builder)
- **Verdict: PERLU PERBAIKAN** — 0 KRITIS, **1 SEDANG** (submit-blocker, perbaikan ~2 menit oleh parent), 2 KECIL

Baris yang diuji (D1):

> I emailed it at 11:59. To myself. Twice. The client got a photo of my cat instead, and honestly, he looks great.

## Verifikasi independen

- **Determinisme:** `main.py` dijalankan sendiri 2× → `/output/entry.txt` byte-identik, sha256 `0c5879749f8faf446225ee6d378932ba27deddfa37530d07129270c95526f815` — **cocok persis** dengan klaim builder. Panjang **112 karakter / 112 byte**, ASCII, tanpa newline akhir, tanpa trailing whitespace. Gate max 120 karakter: **LULUS** (margin 8).
- **Kode:** `main.py` stdlib saja (satu-satunya import `os`); konstanta teks tetap; tanpa network/clock/random/env. Deterministik.
- **Kriteria brief (RULES.txt kit, dibaca langsung — cocok dengan judge-briefs.md §22):** 5 kriteria berurut k1–k5, juri z-ai/glm-5.3-flash, pairwise tanpa seri margin 1–5.
- **Kit check** (`node cli/makefun.mjs check --kit <kit> --repo <repo> --worktree`): **4 passed, 1 failed, 14 skipped, 5 checked at submission** — sama persis dengan klaim builder. Fail hanya `transcripts_present` (bundle dibuat saat submit, diharapkan). Pass: `competition_open`, `snapshot`, `license_osi`, `entrypoint`.
- **Repo lengkap:** LICENSE MIT (Copyright (c) 2026 Budi Hertanto) ✓; `.makefun/owner.json` wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` cocok ✓; BUILD_REPORT.md ada ✓; `duels/` berisi 12 file JSON (10 round-robin + 2 penantang) ✓; git HEAD `b9383a8`, tree bersih sebelum laporan ini.

## Penilaian kritis D1 terhadap 5 kriteria brief (berurut)

1. **k1 — alasan manusia:** LULUS KUAT. Pengakuan orang pertama atas kesalahan manusia nyata (salah kirim email ke diri sendiri; lampiran salah ke klien). Bukan gag meta, bukan skenario spekulatif.
2. **k2 — lucu dari kejutan:** LULUS KUAT. Dua beat: (a) "To myself. Twice." — misdirect, emailnya tidak pernah sampai ke klien; (b) klien malah terima foto kucing + deadpan "and honestly, he looks great". Tawa dari kejutan, bukan senyum dari ide familiar.
3. **k3 — detail konkret:** LULUS KUAT. 11:59, "Twice", foto kucing, klien — empat detail manusia konkret, bukan permintaan maaf samar.
4. **k4 — terdengar diucapkan sungguhan:** LULUS KUAT. Kalimat pendek lisan ("To myself. Twice."), tanpa setup gag yang terlihat. "and honestly, he looks great" adalah suara lisan yang natural.
5. **k5 — wording segar:** LULUS SEBAGIAN. Premis "lampiran salah kirim" adalah keluarga gag yang dikenal; kesegaran D1 ada di kombinasi beat kedua ("Twice" + "he looks great"), bukan di premisnya. Builder sudah mengakui ini secara jujur di BUILD_REPORT.md.

## D1 vs runner-up C1 (penilaian sendiri)

C1 (98 karakter): "I was stuck in the elevator with the only copy from 9:04 to 11:47. We bonded. It still isn't done." — premis lebih segar di k5 (C1 memang menang k5 di duel), satu beat humor yang lembut, detail konkret kuat (9:04–11:47). Tapi di bawah brief yang berurut, k2 mengalahkan k5: D1 menang telak di k2 (dua beat + twist absurd) dan k3 (lebih banyak detail). **D1 adalah pilihan yang benar; C1 tetap pengganti siap pakai bila diperlukan.**

## Audit round-robin builder (DeepSeek, 12 duel)

- **Agregat JSON cocok 12/12** dengan tabel BUILD_REPORT.md (pemenang + margin rata-rata, diverifikasi dari file `duels/*.json`): klasemen D1 4–0, C1 3–1, A1 2–2, F2 1–3, B2 0–4; penantang D1 vs B1 +4,0 dan D1 vs F1 +4,5. **D1 total 6–0.**
- **TEMUAN — artefak kebingungan label DeepSeek (KECIL, catatan untuk parent):** di panggilan urutan-terbalik (call ke-2) hampir semua duel, alasan + pemenang per-kriteria dalam call itu **kontradiksi dengan winner field yang tercatat**. Contoh D1_vs_F1 call 2: alasan + kelima kriteria memihak D1 ("B wins criterion 1 because it offers a concrete human reason… while A is only a meta joke"), tapi winner tercatat label lawannya. Ini artefak yang sama dengan panel DeepSeek Donut Duel (alasan-vs-verdict kontradiksi). **Namun:** bila tiap duel diselesaikan dari isi alasannya (bukan dari winner field), D1 tetap menang keenam duelnya — klasemen 6–0 bertahan. **Margin (+2,5 s.d. +4,5) harus dibaca sebagai perkiraan, bukan angka pasti.** Duel yang benar-benar split (bukan artefak) hanya C1 vs F2 (+0,5). Duel terdekat D1 adalah vs C1 (+2,5) — C1 tetap penantang kredibel.
- **Catatan provider:** seluruh round-robin memakai DeepSeek karena Gemini 503 total (10/10 duel gagal). Kalibrasi DeepSeek tidak mentransfer 1:1 dari Gemini. Saran untuk gerbang sim-judge parent: bila Gemini pulih, duel ulang **D1 vs C1** (satu-satunya duel dekat yang menentukan) dengan provider default.

## Cacat

### SEDANG — README tanpa 3 badge live make.fun (submit-blocker, HARUS diperbaiki sebelum submit)
- README saat ini hanya punya satu badge **statis** `img.shields.io` — bukan badge live make.fun. Submit Donut Duel barusan DITOLAK 422 dengan alasan persis ini (tidak ada `rank.svg` + `reward.svg`).
- Perbaikan (parent, ~2 menit, nama repo dikonfirmasi saat pembuatan repo — diasumsikan `financehubmanager/deadline-excuse`): ganti badge statis dengan 3 baris badge live ini:
  ```
  [![make.fun · u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
  [![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/financehubmanager/deadline-excuse/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
  [![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/financehubmanager/deadline-excuse/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
  ```
- Penolakan 422 karena branding **tidak memakan kuota** entry harian (seperti yang terjadi di Donut Duel) — tapi submit tetap gagal sampai README diperbaiki. Tester TIDAK memperbaiki README sendiri (perintah parent: catat sebagai cacat).

### KECIL-1 — k5 tidak 100% segar
Premis "lampiran salah kirim" adalah keluarga gag yang dikenal. Kekuatan D1 ada di beat kedua, bukan premis. Tidak menghalangi submit; tidak ada perbaikan yang jelas tanpa mengorbankan k2/k3 (C1 lebih segar di k5 tapi kalah di k2/k3).

### KECIL-2 — margin round-robin DeepSeek bersifat perkiraan
Lihat audit di atas (artefak kebingungan label). Klasemen bertahan, margin tidak presisi. Bukan cacat entry; catatan untuk gerbang sim-judge parent (duel ulang D1 vs C1 dengan Gemini bila pulih).

## Kesimpulan
Baris D1 **layak submit** dari sisi isi, determinisme, dan gate — satu-satunya penghalang adalah README (SEDANG). Setelah parent memperbaiki README dengan 3 badge live, entry bisa lanjut ke sim-judge → push → bundle → submit sebelum R1 cutoff 1 Des 04:40 WIB.

## Verifikasi revisi v2 — V9a (koordinator, 1 Des 2026 ~15:05 WIB)

- Baris V9a (115 karakter / 115 byte, ≤120 ✓): "I wrote it on the plane, landed proud, and discovered I'd typed the whole thing on my seatmate's phone. He read it."
- Determinisme: salinan main.py ke /tmp dengan TEXT=V9a, 2× run → output byte-identik, sha256 `f9c57df1f676a6b67a2f447cc6a033448e2f1394db69cf6861eebdc666a31be1`, 115 byte, mode 0644. main.py repo (TEXT=V9a) 2× run → sha256 SAMA persis.
- Tester independen (V9): LAYAK SUBMIT sebagai penantang; V9a memperbaiki V9 (beat kedua "He read it.") dan menang head-to-head 2–0 (+2,5, k2) di duel fixer. Cacat SEDANG tester (k1 implisit) masih belum sepenuhnya diperbaiki V9a — dicatat jujur di REVISION_REPORT.md.
