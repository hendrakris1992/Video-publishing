# Pilot 1: Mengenal angka 1 sampai 10 (lagu + animasi)

Status: DRAF. Semua asumsi (usia 3 sampai 5, bahasa Indonesia, vertikal 9:16, sekitar 40 detik) menunggu konfirmasi pengguna.

## Lirik asli (draf, 10 baris + penutup)
Lirik dibuat baru, tidak meniru lagu yang sudah ada. Jumlah benda sama persis dengan angkanya; setiap angka ditampilkan besar di layar.

[Verse]
Satu, satu, ada satu bola
Dua, dua, ada dua kucing
Tiga, tiga, tiga apel merah
Empat, empat, empat balon
Lima, lima, lima jari di satu tangan

[Verse]
Enam, enam, enam kupu-kupu
Tujuh, tujuh, tujuh bintang
Delapan, delapan, delapan jeruk
Sembilan, sembilan, sembilan ikan
Sepuluh, sepuluh, sepuluh jari di dua tangan

[Chorus]
Satu sampai sepuluh, ayo hitung bersama
Satu sampai sepuluh, pintar semua

## Storyboard (silent dulu; audio menyusul)
| Adegan | Detik | Layar | Gerak |
|---|---|---|---|
| Judul | 0 sampai 3 | "Ayo Berhitung 1 sampai 10" | masuk pelan |
| 1 sampai 10 | 3 sampai 33 | angka besar di tengah; sebanyak angka itu bentuk sederhana (bola, kucing, apel, balon, jari, kupu-kupu, bintang, jeruk, ikan, jari) muncul satu per satu sambil dihitung | tiap benda muncul bergantian, angka menyala saat dihitung |
| Penutup | 33 sampai 40 | deretan 1 sampai 10, "Pintar semua!" | semua angka bergantian menyala |

Visual: bentuk digambar dengan kode (SVG), warna cerah dan kontras tinggi, teks besar, area aman 9:16. Tanpa AI. Rendernya memakai pipeline `video-render`; template masih contoh keuangan jadi adegan perlu dibuat baru, dan yang teruji hanya render tanpa suara.

## Daftar klaim
- Jumlah dan nama angka (satu sampai sepuluh) dalam bahasa Indonesia.
- Lima jari di satu tangan, sepuluh jari di dua tangan.
- Selain itu tidak ada klaim.

## Audio: keputusan yang dibutuhkan
Lagu butuh vokal bahasa Indonesia. `speak.py` (Voice A) hanya bahasa Inggris dan tidak bernyanyi. Pilihan:
1. **Rekam sendiri** (menyanyi atau menghitung berirama). Gratis, sumber jelas, saya sesuaikan animasi dengan rekamanmu.
2. **OpenArt `text-to-song`**: menyanyikan lirik yang diberikan. 40 detik = 80 kredit OpenArt (saldo sekarang 0). Kualitas bahasa Indonesia dan syarat lisensi komersial **belum diperiksa**.
3. **Higgsfield text-to-speech** (menghitung berirama, bukan bernyanyi): dukungan bahasa Indonesia belum diperiksa, biaya belum dikutip.
4. Rilis tanpa suara dulu, hanya animasi dan teks.
