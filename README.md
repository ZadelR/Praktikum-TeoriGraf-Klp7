<<<<<<< HEAD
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
*(Dokumentasi alur penggunaan, input, dan output akan ditambahkan setelah kode Praktikum 2 selesai diperbarui.)*
=======
# Praktikum Teori Graf KLP 7
Praktikum 1 ( TG 02 - Tree) dan Praktikum 2 (TG 03 - Traversal) Kelompok 7
>>>>>>> e4a7a48c10dea3fcb3b1e59a220fd7281fdf60ee
