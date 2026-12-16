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

Program untuk menyelesaikan permasalahan *The Knight's Tour* pada papan catur berukuran $8 \times 8$ (64 kotak) menggunakan heuristik *Warnsdorff's rule* yang dikombinasikan dengan *backtracking* dan *tie-breaker* acak, lengkap dengan dukungan mode *Open Tour* maupun *Closed Tour* serta opsi penyimpanan visualisasi rute ke file gambar `.png`.

### 1. Cara Penggunaan
1. *(Opsional)* Instal library `matplotlib` jika ingin menyimpan gambar visualisasi rute perjalanan kuda:
   ```bash
   pip install matplotlib
   ```
2. Buka terminal dan masuk ke direktori `praktikum2traversal`:
   ```bash
   cd praktikum2traversal
   ```
3. Jalankan program utama:
   ```bash
   python -u "theKnight'sTour.py"
   ```
4. Ikuti alur input interaktif melalui terminal:
   * **Masukkan baris awal (`0-7`):** Menentukan koordinat baris awal bidak kuda.
   * **Masukkan kolom awal (`0-7`):** Menentukan koordinat kolom awal bidak kuda.
   * **`a` — Open Tour:** Kuda mengunjungi seluruh 64 kotak tepat satu kali dan berakhir di kotak ke-64 tanpa keharusan menyerang kotak awal.
   * **`b` — Closed Tour:** Kuda mengunjungi seluruh 64 kotak tepat satu kali dengan kotak ke-64 berada pada posisi yang menyerang (*attacking square*) kotak awal.
   * **Simpan gambar visualisasi (`y`/`n`):** Menyimpan grafik rute perjalanan kuda ke file `open_tour.png` atau `closed_tour.png`.

### 2. Format Input
* **Koordinat Awal (Baris & Kolom):** Bilangan bulat dari `0` hingga `7` yang dimasukkan secara bertahap.
  ```text
  0
  0
  ```
* **Pilihan Jenis Tour:** Huruf `a` (untuk *Open Tour*) atau `b` (untuk *Closed Tour*).
* **Opsi Simpan Gambar PNG:** Huruf `y` (ya) atau `n` (tidak).

### 3. Contoh Output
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
33 | 56 |  2 | 37 | 20 | 23 |  4 | 17
-----------------------------------------
...
-----------------------------------------

Rute Perjalanan (baris, kolom):
(0,0) -> (1,2) -> ... -> (2,1) -> (0,0) [menyerang awal]
Total langkah tercatat: 64 kotak
Kotak akhir menyerang kotak awal (Closed Tour): True

Simpan gambar visualisasi rute ke PNG? (y/n): y

Gambar rute tersimpan di: closed_tour.png
```
