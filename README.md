# 8-Puzzle AI Lab - Python CLI (`8PUZZLE-KODEMATKUL-NIM`)

Implementasi permainan **8-Puzzle** sederhana berbasis **Python 3 CLI (Command Line Interface)** tanpa library eksternal (100% Python Standard Library), dilengkapi **4 algoritma pencarian Kecerdasan Buatan (AI)**, detektor solvability, mode bermain interaktif, perbandingan performa, dan **Batch Problem Solver**.

---

## Fitur Utama

1. **4 Algoritma Pencarian (Uninformed & Informed AI):**
   - **A* (Manhattan Distance)** (`f(n) = g(n) + h_manhattan(n)`) : Optimal, Complete, paling hemat node.
   - **A* (Misplaced Tiles / Hamming)** (`f(n) = g(n) + h_hamming(n)`) : Optimal, Complete.
   - **Greedy Best-First Search** (`f(n) = h_manhattan(n)`) : Cepat, Non-Optimal.
   - **Breadth-First Search (BFS)** : Uninformed Search, Optimal.

2. **Jumlah Problem Solving yang Dapat Diselesaikan:**
   - Dari $9! = 362.880$ total permutasi papan 3x3, terdapat tepat **$9! / 2 = 181.440$ konfigurasi solvable** (inversi genap) dengan kedalaman maksimum **31 langkah** (*God's Number*).
   - Program mendeteksi otomatis apakah suatu konfigurasi **solvable** atau **unsolvable** melalui perhitungan **Inversion Count**.
   - Tersedia menu **Batch Problem Solver** untuk menyelesaikan puluhan hingga ratusan puzzle acak unik sekaligus.

3. **Mode Bermain Terminal (WASD):**
   - Geser tile dengan `W/A/S/D`, minta saran langkah optimal A* (`H`), batalkan langkah (`Z`), acak papan baru (`R`), serta penilaian peringkat efisiensi (`S/A/B/C`) dibanding langkah optimal A*.

---

## Struktur File (Hanya 3 File Inti)

```text
8PUZZLE-KODEMATKUL-NIM-PYTHON/
├── puzzle.py        # Representasi state, Inversion Count, heuristik, generator, ASCII board
├── solvers.py       # 4 Algoritma (A* Manhattan, A* Misplaced, Greedy BFS, BFS) + Batch Benchmark
├── main.py          # Antarmuka CLI interaktif (Menu Utama & Mode Main Manual)
├── test_puzzle.py   # Pengujian otomatis (unittest)
└── README.md        # Dokumentasi proyek
```

---

## Cara Menjalankan

Pastikan Python 3.8+ terpasang (tidak perlu `pip install` apapun):

```bash
# Jalankan aplikasi CLI interaktif
python main.py

# Jalankan pengujian otomatis (unit test)
python -m unittest -v test_puzzle.py
```

---

## Panduan Upload ke GitHub

Ubah nama folder sesuai format tugas (`8PUZZLE-KODEMATKUL-NIM`), lalu jalankan:

```bash
git init
git add .
git commit -m "Initial commit: 8-Puzzle Python CLI & Multi-Algorithm AI Solver"
git branch -M main
git remote add origin https://github.com/<USERNAME_GITHUB>/8PUZZLE-KODEMATKUL-NIM.git
git push -u origin main
```
