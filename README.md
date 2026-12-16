# Praktikum Teori Graf - Kelompok 7

## Anggota Kelompok
| NRP | Nama |
| :--- | :--- |
| 5025251221 | Rachmat Ahzadel |
| 5025251093 | Muhammad Hanif Musyafa |
| 5025251203 | Muhammad Aqilah Arianto |

---

## Praktikum 1 — LMIS Berbasis Tree (`implementLMIS.py`)

Program untuk mencari seluruh *Largest Monotonically Increasing Subsequence* (LMIS) dari suatu urutan bilangan menggunakan pendekatan struktur data *Tree*, lengkap dengan statistik jumlah *vertex* dan *edge* serta visualisasi pohonnya.

### 1. Cara Penggunaan
1. Buka terminal dan masuk ke direktori `praktikum1tree`:
   ```bash
   cd praktikum1tree
   ```
2. Jalankan program utama:
   ```bash
   python implementLMIS.py
   ```
3. Pilih menu sesuai kebutuhan melalui terminal:
   * **`1` — Input manual:** Memasukkan deretan bilangan bulat secara langsung.
   * **`2` — Generate acak:** Membangkitkan urutan bilangan acak (*random*) secara otomatis.
   * **`3` — Baca dari file:** Memuat urutan bilangan dari file eksternal berformat `.txt` atau `.csv`.
   * **`4` — Ubah mode perbandingan:** Mengganti syarat urutan antara *Strictly Increasing* (`<`) dan *Monotonically Increasing* (`<=`).
   * **`5` — Ubah tampilan visualisasi tree:** Mengaktifkan atau menonaktifkan tampilan struktur *tree* di terminal.
   * **`6` — Simpan hasil ke file:** Mengekspor hasil analisis terakhir ke dalam file `.txt`.
   * **`0` — Keluar:** Menghentikan program.

### 2. Format Input
* **Input Manual / File (`.txt` atau `.csv`):** Deretan bilangan bulat yang dipisahkan oleh spasi atau koma.
  ```text
  11, 5, 14, 1, 10, 16, 13, 0, 4, 20
  ```
* **Input Random:** Jumlah elemen bilangan yang ingin dibangkitkan oleh program.

### 3. Contoh Output
```text
======================================================================
HASIL ANALISIS LARGEST MONOTONICALLY INCREASING SUBSEQUENCE
======================================================================
Urutan Input (10 elemen) : [11, 5, 14, 1, 10, 16, 13, 0, 4, 20]
Mode Perbandingan        : Strictly Increasing (a < b)
Panjang LMIS Maksimum    : 4
Jumlah Subsequence LMIS  : 6
Statistik Tree           : 62 vertex, 61 edge (Teorema 2-2: e = v - 1)

Daftar Subsequence Terpanjang:
  1. [11, 14, 16, 20]
  2. [5, 14, 16, 20]
  3. [5, 10, 16, 20]
  4. [5, 10, 13, 20]
  5. [1, 10, 16, 20]
  6. [1, 10, 13, 20]

Visualisasi Tree:
(ROOT)
├── 11
│   └── 14
│       └── 16
│           └── 20
...
```

---

## Praktikum 2 — Knight's Tour (`theKnight'sTour.py`)


# The Knight's Tour (Papan 8x8)

Program Python untuk menyelesaikan permasalahan **The Knight's Tour** pada papan catur berukuran $8 \times 8$ (64 kotak) menggunakan pendekatan heuristik **Warnsdorff** yang dikombinasikan dengan *backtracking* dan *tie-breaker* acak. Program mendukung **Open Tour** maupun **Closed Tour**, menampilkan matriks urutan langkah, daftar koordinat perjalanan, serta opsi menyimpan visualisasi rute ke file gambar PNG.

---

## Deskripsi Program

Dalam teori graf, langkah bidak kuda pada papan catur $8 \times 8$ dapat dimodelkan sebagai lintasan pada graf di mana setiap kotak merupakan simpul (*vertex*) dan setiap gerakan berbentuk `L` (`|Δx| = 2, |Δy| = 1` atau `|Δx| = 1, |Δy| = 2`) merupakan sisi (*edge*).

Program ini mengimplementasikan dua mode perjalanan:
1. **Open Tour (`a`)**: Kuda mengunjungi seluruh 64 kotak tepat satu kali dan berakhir di kotak ke-64 tanpa keharusan menyerang kotak awal.
2. **Closed Tour (`b`)**: Kuda mengunjungi seluruh 64 kotak tepat satu kali dan kotak ke-64 berada pada posisi yang menyerang (*attacking square*) kotak awal.

Untuk mempercepat pencarian sekaligus menghindari jalan buntu (terutama pada *Closed Tour*), program memprioritaskan langkah lanjutan dengan jumlah opsi keluar paling sedikit (*Warnsdorff's rule*) serta memberikan prioritas tambahan pada langkah-langkah akhir agar dapat kembali ke kotak awal.

---

## Prasyarat & Cara Menjalankan

### Prasyarat
* **Python 3** terpasang di sistem operasi.
* **`matplotlib`** *(opsional)* — diperlukan jika ingin menyimpan gambar visualisasi rute ke format `.png`.

Instalasi `matplotlib` (jika diperlukan):
```
pip install matplotlib
```
Cara menjalankan
```
python -u "theKnight'sTour.py"
```

## Cara Penggunaan

Setelah program dijalankan, ikuti alur input interaktif di terminal:

1. **Masukkan baris awal (`0-7`)**: Ketik angka baris mulai dari `0` sampai `7`, lalu tekan `Enter`.
2. **Masukkan kolom awal (`0-7`)**: Ketik angka kolom mulai dari `0` sampai `7`, lalu tekan `Enter`.
3. **Pilih jenis tour (`a` atau `b`)**:
   * Ketik **`a`** untuk **Open Tour** (kuda mengunjungi seluruh 64 kotak tanpa harus menyerang kotak awal).
   * Ketik **`b`** untuk **Closed Tour** (kuda mengunjungi seluruh 64 kotak dan kotak terakhir menyerang kotak awal).
4. **Tunggu proses pencarian**: Program akan menampilkan status pencarian beserta waktu eksekusinya (`detik`).
5. **Tinjau hasil di terminal**:
   * **Matriks Urutan Kunjungan (`1..64`)**: Menampilkan nomor urutan langkah kuda pada tiap kotak papan $8 \times 8$.
   * **Rute Perjalanan**: Menampilkan urutan koordinat `(baris, kolom)` dari langkah ke-1 hingga ke-64 (beserta verifikasi serangan kembali ke kotak awal untuk *Closed Tour*).
6. **Simpan gambar visualisasi (`y`/`n`)**:
   * Ketik **`y`** untuk menyimpan gambar rute perjalanan ke file `open_tour.png` atau `closed_tour.png` (membutuhkan `matplotlib`).
   * Ketik **`n`** jika hanya ingin melihat hasil teks di terminal.

### Contoh Sesi Penggunaan

```text
=== THE KNIGHT'S TOUR (8x8) ===
Masukkan baris awal (0-7): 0
Masukkan kolom awal (0-7): 0
Pilih jenis tour (a = Open Tour, b = Closed Tour): b
Sedang mencari rute, harap tunggu...
Rute ditemukan dalam 0.015 detik.

Matriks Urutan Kunjungan (1..64):
-----------------------------------------
 1 | 38 | 55 | 34 |  3 | 36 | 19 | 22
-----------------------------------------
...
-----------------------------------------

Rute Perjalanan (baris, kolom):
(0,0) -> (1,2) -> ... -> (0,0) [menyerang awal]
Total langkah tercatat: 64 kotak
Kotak akhir menyerang kotak awal (Closed Tour): True

Simpan gambar visualisasi rute ke PNG? (y/n): n
```


