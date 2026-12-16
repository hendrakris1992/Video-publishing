# Audio pilot profesi: uji coba lagu "Pilot Mimi"

Tanggal: 2026-12-16. Status: **UJI COBA, tidak boleh diunggah atau dimonetisasi.**

## Sumber dan lisensi
- **Suara:** Piper `id_ID-news_tts-medium` (rhasspy/piper-voices). Model card menyebut dataset https://github.com/s-sakti/data_indsp_news_tts dengan lisensi **CC BY-NC-SA 4.0** (non-komersial, share-alike). Jadi hasil suaranya hanya untuk uji coba. Mesin Piper sendiri berlisensi MIT (menurut sumber pihak ketiga; belum diverifikasi ke repo resminya).
- **Musik latar:** dibuat dari kode (`tools/make_song.py`), nada sinus dan peluruhan eksponensial, tanpa sampel. Asli untuk proyek ini.
- **Bukan nyanyian:** Piper adalah TTS, jadi lagu ini berupa ucapan berirama di atas musik, bukan vokal bernyanyi.
- File audio hasil (`.mp3`, `.wav`) tidak dimasukkan ke git karena turunan dari data CC BY-NC-SA.

## Cara membuat ulang
1. `python3 -m venv env && env/bin/pip install piper-tts numpy`
2. Unduh `id_ID-news_tts-medium.onnx` dan `.onnx.json` dari https://huggingface.co/rhasspy/piper-voices/tree/main/id/id_ID/news_tts/medium ke folder `voices/` (dua tingkat di atas folder keluaran).
3. `env/bin/python -I tools/make_song.py <folder-keluaran>`; butuh ffmpeg dengan filter rubberband.

## Lirik (draf, usia 3 sampai 5 tahun, 37 detik)
1. Halo, halo, aku Pilot Mimi!
2. Memakai seragam dan topi.
3. Pilot menerbangkan pesawat tinggi.
4. Sebelum terbang, periksa dulu.
5. Bicara lewat radio ke menara bandara.
6. Terbang di atas awan putih.
7. Hore, hore! Mendarat dengan selamat.
8. Mimi senang! Kamu mau jadi pilot juga?

Penyesuaian suara untuk karakter kucing yang lucu: kecepatan bicara sedikit diperlambat, nada dinaikkan sekitar 22 persen, dan diselaraskan ke irama 90 BPM.
