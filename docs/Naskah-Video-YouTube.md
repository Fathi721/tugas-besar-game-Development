# Naskah & Panduan Rekaman Video YouTube (30% Nilai)

- **Estimasi Durasi:** 6 - 8 menit (padat, jelas, langsung demo + bedah kode)
- **Format Rekaman:** Screen recording (OBS Studio / Windows Game Bar `Win+G` / Loom) dengan resolusi 1080p, suara jelas (disarankan mikrofon dekat atau webcam pojok kanan bawah).
- **Yang Perlu Dibuka Sebelum Mulai Rekam:**
  1. VS Code / editor menampilkan folder `8PUZZLE-KODEMATKUL-NIM-PYTHON` (`puzzle.py`, `solvers.py`, `main.py`, `test_puzzle.py`).
  2. Terminal PowerShell sudah berada di folder proyek (`cd C:\Users\Rabee\.gemini\antigravity\scratch\8PUZZLE-KODEMATKUL-NIM-PYTHON`) dengan ukuran font besar (14-16pt) agar mudah dibaca dosen.
  3. Browser menampilkan tab repositori GitHub `8PUZZLE-KODEMATKUL-NIM` (opsional untuk pembukaan).

---

## Segmen 1: Pembukaan & Perkenalan (0:00 - 0:45)

**Tampilan Layar:** Folder proyek & `README.md` (atau halaman GitHub).

**Skrip Bicara:**
> "Halo, perkenalkan nama saya **[NAMA KAMU]**, NIM **[NIM KAMU]**, dari mata kuliah **[NAMA & KODE MATKUL]** Universitas Esa Unggul.
> Pada video ini saya akan mendemonstrasikan dan menjelaskan tugas besar **8-Puzzle** yang saya bangun menggunakan **Python 3 (CLI)** tanpa library eksternal.
> Aplikasi ini mengimplementasikan empat algoritma pencarian sekaligus, yaitu **A* dengan Manhattan Distance**, **A* dengan Misplaced Tiles**, **Greedy Best-First Search**, dan **Breadth-First Search (BFS)**, lengkap dengan pengecekan solvability dan **Batch Problem Solver**."

---

## Segmen 2: Penjelasan Ruang Masalah & Spesifikasi B (0:45 - 1:45)

**Tampilan Layar:** Buka `puzzle.py` (baris 1 sampai 58: `GOAL_STATE`, `TOTAL_SOLVABLE_STATES`, `count_inversions`, `is_solvable`, `manhattan_distance`, `misplaced_tiles`).

**Skrip Bicara:**
> "Pertama, kita lihat file `puzzle.py`. Di sini papan 3x3 direpresentasikan sebagai `tuple` berisi 9 angka dari 0 sampai 8, di mana angka `0` menandakan ruang kosong, dan kondisi Goal adalah `(1, 2, 3, 4, 5, 6, 7, 8, 0)`.
>
> Untuk menjawab spesifikasi jumlah problem solving yang bisa diselesaikan: papan 3x3 memiliki total `9! = 362.880` permutasi. Namun secara matematis, pada grid berukuran ganjil 3x3, sebuah konfigurasi hanya bisa diselesaikan jika jumlah **inversi**-nya genap. Jadi tepat setengahnya, yaitu **181.440 problem**, dijamin 100% dapat diselesaikan oleh solver ini, dengan langkah optimal terjauh sebanyak **31 langkah** (*God's Number*).
>
> Di fungsi `count_inversions()` dan `is_solvable()`, program mengecek paritas inversi sebelum pencarian dimulai, sehingga konfigurasi mustahil seperti `[1,2,3,4,5,6,8,7,0]` langsung terdeteksi tanpa membuang waktu.
> Lalu di bawahnya ada dua fungsi heuristik untuk AI:
> 1. `manhattan_distance()` menghitung total jarak vertikal dan horizontal tiap tile ke posisi targetnya.
> 2. `misplaced_tiles()` menghitung jumlah tile yang belum berada di posisi Goal."

---

## Segmen 3: Bedah Kode 4 Algoritma AI (1:45 - 3:30)

**Tampilan Layar:** Buka `solvers.py` (sorot `solve_astar`, `solve_greedy`, `solve_bfs`, dan `run_batch_benchmark`).

**Skrip Bicara:**
> "Sekarang kita masuk ke inti kecerdasan buatannya di `solvers.py`.
>
> Pertama adalah fungsi `solve_astar()`. Di sini kita memakai **Priority Queue Binary Min-Heap** lewat modul bawaan `heapq` dengan fungsi evaluasi `f(n) = g(n) + h(n)`. `g(n)` adalah jumlah langkah yang sudah ditempuh, sedangkan `h(n)` adalah estimasi heuristik. Karena Manhattan dan Misplaced bersifat *admissible* (tidak pernah melebih-lebihkan jarak sebenarnya), A* dijamin menemukan jalur **paling pendek (optimal)**. Dictionary `best_g` mencegah kita mengekspansi ulang state yang biayanya lebih mahal, dan `came_from` menyimpan parent untuk merekonstruksi jalur solusi dengan `_reconstruct_path()`.
>
> Kedua adalah `solve_greedy()`, atau **Greedy Best-First Search**, yang hanya memakai `f(n) = h(n)`. Algoritma ini cepat karena selalu mengejar heuristik terkecil, tetapi tidak memperhitungkan `g(n)`, sehingga jalurnya tidak selalu optimal.
>
> Ketiga adalah `solve_bfs()`, yaitu **Uninformed Search** memakai antrean FIFO `collections.deque`. BFS mengecek level demi level sehingga solusinya optimal, tetapi jumlah node yang diekspansi membengkak secara eksponensial pada kasus yang dalam.
>
> Terakhir ada `run_batch_benchmark()` untuk menguji puluhan hingga ratusan puzzle acak unik sekaligus dan membandingkan rata-rata langkah, rasio optimalitas, jumlah node, dan waktu eksekusi keempat algoritma."

---

## Segmen 4: Demo Langsung di Terminal (3:30 - 6:30)

**Tampilan Layar:** Pindah ke jendela PowerShell. Jalankan perintah berikut satu per satu sambil dijelaskan:

### Demo 4A: Unit Test Otomatis
Ketik:
```powershell
python -m unittest -v test_puzzle.py
```
**Skrip Bicara:**
> "Pertama saya jalankan unit test otomatis untuk membuktikan semua fungsi berjalan benar, termasuk deteksi state unsolvable, preset 6/14/20 langkah, kasus tersulit 31 langkah, dan batch 25 puzzle. Hasilnya 4 dari 4 test **OK** dalam kurang dari 1 detik."

### Demo 4B: Jalankan CLI & Main Manual
Ketik:
```powershell
python main.py
```
1. Pilih menu **`1`** (Main Manual):
   - Ketik **`h`** untuk memperlihatkan fitur **Saran AI (A*)**.
   - Ketik **`w`** atau **`a`** untuk menggeser tile sesuai saran, lalu ketik **`z`** untuk menunjukkan fitur **Undo**.
   - Ketik **`q`** untuk kembali ke Menu Utama.

### Demo 4C: Bandingkan 4 Algoritma pada Preset Menengah (14 Langkah)
2. Pilih menu **`3`** (Bandingkan 4 Algoritma):
   - Tunjukkan tabel hasil di terminal:
     - **A* Manhattan**: 14 langkah (Optimal), hanya ~41 node (~0.3 ms)
     - **A* Misplaced**: 14 langkah (Optimal), ~144 node
     - **Greedy BFS**: 22 langkah (+8 langkah / tidak optimal), ~46 node
     - **BFS**: 14 langkah (Optimal), ~2.044 node (~50x lebih banyak dari A* Manhattan!)

### Demo 4D: Uji Kasus Tersulit (God's Number 31 Langkah) & Unsolvable
3. Pilih menu **`5`** -> pilih **`4`** (Ekstrem 31 langkah `[8,6,7,2,5,4,3,0,1]`):
   - Pilih menu **`2`** -> pilih **`1`** (A* Manhattan) -> ketik **`n`** (atau **`y`** dengan jeda `0.05` detik untuk animasi cepat!).
   - Tunjukkan bahwa kasus tersulit 8-Puzzle berhasil diselesaikan tepat dalam **31 langkah** dalam hitungan puluhan milidetik!
4. Pilih menu **`5`** -> pilih **`5`** (Tidak Dapat Diselesaikan `[1,2,3,4,5,6,8,7,0]`):
   - Pilih menu **`2`** -> pilih **`1`** -> tunjukkan deteksi otomatis: *"Inversi ganjil: papan tidak dapat diselesaikan."*

### Demo 4E: Batch Problem Solver (Bukti Spesifikasi B)
5. Pilih menu **`4`** (Batch Problem Solver):
   - Masukkan **`25`** puzzle acak unik, pilih tingkat **`2`** (Menengah).
   - Tunjukkan bahwa **A* Manhattan** menyelesaikan **25/25 (100%)** dengan **100% optimal** dan rata-rata node ratusan saja, jauh lebih efisien dibanding A* Misplaced dan BFS, serta jauh lebih optimal dibanding Greedy BFS.
6. Pilih menu **`0`** untuk keluar.

---

## Segmen 5: Penutup (6:30 - 7:00)

**Tampilan Layar:** Kembali ke `README.md` atau halaman GitHub.

**Skrip Bicara:**
> "Demikian demo dan penjelasan kode proyek 8-Puzzle Python CLI saya. Kesimpulannya, penggunaan algoritma kecerdasan buatan **A* dengan heuristik Manhattan Distance** mampu menjamin solusi optimal pada seluruh 181.440 konfigurasi 8-Puzzle yang solvable dengan ekspansi node puluhan hingga ratusan kali lebih hemat dibanding BFS.
> Link repositori GitHub dan dokumen penjelasan lengkap Google Docs sudah saya lampirkan pada form pengumpulan. Terima kasih!"

---

## Checklist Sebelum Upload ke YouTube & Kirim Jawaban

- [ ] **GitHub (35%):** Repositori bernama `8PUZZLE-KODEMATKUL-NIM` bersifat **Public** dan bisa dibuka tanpa login (cek di Incognito).
- [ ] **Google Docs (35%):** Upload `docs/Laporan-8PUZZLE-KODEMATKUL-NIM.docx` ke Google Drive -> klik kanan -> *Open with Google Docs* -> lengkapi `[NAMA MAHASISWA]`, `[NIM]`, `[KODE MATKUL]`, `[LINK GITHUB]`, `[LINK YOUTUBE]` -> klik **Share** -> **Anyone with the link (Viewer)** -> salin link.
- [ ] **YouTube (30%):** Upload video dengan visibilitas **Public** atau **Unlisted** (JANGAN *Private*!) -> cek link di Incognito -> salin link.
- [ ] Kirimkan ketiga link sesuai format dosen:
  - A. Link GitHub: `https://github.com/.../8PUZZLE-KODEMATKUL-NIM`
  - B. Link Google Docs: `https://docs.google.com/document/d/...`
  - C. Link YouTube: `https://youtu.be/...`
