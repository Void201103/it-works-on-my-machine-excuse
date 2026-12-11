# FEED_CHECK — u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016

Ditulis SEBELUM submit, 2026-12-11 ~10:30 WIB. Bukan bounty forecast/call, jadi poin harga spot tidak berlaku.

## 1. Feed live yang dibaca

- Sumber: `GET /api/competitions/<slug>/submissions?limit=100`, 6 halaman (cursor pagination), 11 Des 2026 ~10:20 WIB.
- Total: **420 judul mentah, 407 unik** (judul selain "It Works on My Machine: One Line Excuse" generik). Kompetisi sudah punya 531 submission saat dicek.
- Catatan: source repo di-withhold, jadi yang terlihat publik adalah judul submission — pada mayoritas entry, judul itu sendiri adalah baris excuse-nya (terlihat dari judul-judul yang berbentuk kalimat lengkap). File `feed-titles.json` (407 judul) tersimpan di `~/workspace/makefun/`.
- Pola yang mendominasi feed (~60%+): cache hangat/"Tuesday's cache", `.env` dari March yang tidak di-commit, CEO/CFO double-click Pay jam 3:07/9:04, `/etc/hosts` mengarah ke localhost, `localhost:3000`, `DEMO_MODE=please`, serta judul generik ("It Works on My Machine") dan judul dua-kata hasil generate ("Bold Sonar JNW5M", "Ample Eclipse XYV4K", dst.).

## 2. Tiga entry terkuat di feed dan kenapa kuat

1. **"because my laptop WAS production — the only database lived in a Docker volume named final_final2, so when our intern shut the lid at 9:04 a.m., the CEO watched production take a nap."**
   Kuat karena mekanismenya absurd tapi benar (laptop ITU production), artefak bernama persis (`final_final2`), orang bernama persis (intern, CEO), jam persis (9:04 a.m.), dan punchline visual ("production take a nap"). Memenuhi semua kriteria juri sekaligus.
2. **"macOS forgave Config.json vs config.json; Linux didn't — the deploy died at 2:13 a.m. while the client watched the 404s roll in on the big screen."**
   Kuat karena mekanisme spesifik dan nyata (case-sensitive filesystem), kontras dua kata ("forgave / didn't"), jam persis, saksi persis, dan detail visual (404s on the big screen).
3. **"Localhost trusted me: one seeded user, an October feature flag, and a clock set to Jakarta; production at 2:47 a.m. had 40,000 strangers, no flag, and our CFO watching checkout spin forever."**
   Kuat karena struktur kontras paralel lokal-vs-prod, angka konkret (40,000 strangers), jam persis, orang bernama (CFO), dan akhiran yang bisa dibayangkan semua orang.

## 3. Kenapa entry kita lebih kuat — spesifik, bukan klaim umum

Entry kita:
> It works on my machine — 4242 4242 4242 4242 has never once been declined, and the CEO's real card was, at 9:04, live in front of fifty investors. (146 karakter)

- **Mekanisme segar yang tidak dipakai siapa pun di feed**: kartu tes Stripe `4242 4242 4242 4242` vs kartu asli. Feed hanya menyinggung "test Stripe key" secara generik; tidak satu pun dari 407 judul yang memakai nomor kartu tes 4242. Ini artefak yang dikenali instan oleh setiap developer — tidak butuh setup, lucunya mendarat dalam sekali baca.
- **Kontras satu kalimat yang bersih**: "never once been declined" → "was [declined]" — pembalikan yang sama strukturnya dengan entry #1 di atas, tapi dengan objek yang lebih universal (semua orang pernah pakai kartu tes; tidak semua orang pernah pakai Docker volume `final_final2`).
- **Kriteria juri 4 terpenuhi ganda**: jam persis (9:04) DAN orang persis (CEO) DAN jumlah penonton (fifty investors) — tiga detail konkret, bukan satu.
- **Tidak memakai trope jenuh**: tanpa cache, tanpa `.env` March, tanpa double-click, tanpa `/etc/hosts` — semua sudah dipakai puluhan entry lain, sehingga entry dengan trope itu akan kalah di perbandingan pairwise melawan sesamanya.
- **Relatabilitas (kriteria 5)**: setiap developer pernah demo checkout dengan kartu tes dan pernah melihat kartu asli ditolak; kalimat ini adalah versi satu baris dari pengalaman itu.
