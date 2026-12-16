# Proyek video anak: pilot

Dimulai 2026-12-16. Dua pilot untuk menguji alur kerja sebelum membuat seri.

| Pilot | Tema | Cara visual | Status |
|---|---|---|---|
| `angka-1-10/` | Mengenal angka 1 sampai 10, lagu + animasi | Animasi dari kode (pipeline Chris), tanpa AI | Draf lirik dan storyboard, menunggu keputusan audio |
| `profesi-pilot/` | Mengenal profesi pilot | Gambar karakter dan adegan dari AI (Higgsfield), dirakit dengan pipeline | Draf naskah dan storyboard, menunggu approval kredit |

## Keputusan pengguna (belum ada jawaban = belum diputuskan)
- Diputuskan: kedua pilot dibuat; pilot profesi memakai visual AI; pilot angka berupa lagu + animasi.
- Diputuskan 2026-12-16: usia penonton 3 sampai 5 tahun, bahasa Indonesia, platform ponsel vertikal 9:16, panjang sekitar 30 sampai 40 detik, maskot pilot berupa kucing yang lucu (Pilot Mimi).
- Suara: uji coba dengan Piper `id_ID` (gratis). Lisensi dataset non-komersial, jadi hanya uji coba (lihat `profesi-pilot/audio.md`).
- **Belum diputuskan:** sumber suara dan lagu untuk versi yang diunggah (rekam sendiri atau alat berlisensi jelas), karakter pilot angka 1 sampai 10.

## Aturan khusus proyek anak
- Semua aturan `CLAUDE.md` berlaku, termasuk **approval pengguna untuk setiap pemakaian kredit Higgsfield atau alat berbayar lain** (prompt persis, file per peran, resolusi, biaya, lalu tunggu "approve").
- Setiap naskah, storyboard, dan hasil melewati skill `kids-content-review`.
- Pengecualian aturan "tanpa musik": pilot angka memang berbentuk lagu. Sumber lagunya harus disetujui pengguna dan lisensinya dicatat di `angka-1-10/audio.md`.
- Tidak ada foto, video, atau suara anak sungguhan di alat AI.

## Anggaran (per 2026-12-16)
- Higgsfield: paket Lite, **100 kredit**, tanpa jatah unlimited. Kutipan biaya dari Higgsfield (belum dikirim): 1 gambar karakter Nano Banana 2.1 = 1,5 kredit; klip 5 detik 720p vertikal: Wan 3.0 Prime = 13,75 kredit, Seedance 2.5 = 35 kredit.
- OpenArt: saldo 0. `text-to-song` 40 detik = 80 kredit OpenArt (belum terjangkau).
