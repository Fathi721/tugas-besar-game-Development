"""
8-Puzzle AI Lab (Python CLI)
Jalankan dengan: python main.py
"""

import time
from typing import List, Tuple

import puzzle as core
import solvers


def ask(prompt: str) -> str:
    """Membaca input terminal dan membersihkan spasi serta BOM UTF-8 (Windows pipe)."""
    return input(prompt).lstrip("\ufeff").strip()


def print_header() -> None:
    print("=" * 62)
    print("  8-PUZZLE AI LAB (PYTHON CLI)")
    print("  Algoritma: A* Manhattan | A* Misplaced | Greedy BFS | BFS")
    print("=" * 62)


def print_board_status(board: Tuple[int, ...], moves: int = 0) -> None:
    inv = core.count_inversions(board)
    solvable_str = "Solvable (Genap)" if inv % 2 == 0 else "Unsolvable (Ganjil)"
    print()
    print(core.format_board(board))
    print(
        f"State: {list(board)} | Langkah: {moves} | "
        f"Manhattan h(n): {core.manhattan_distance(board)} | "
        f"Inversi: {inv} ({solvable_str})"
    )


def play_interactive(start_board: Tuple[int, ...]) -> Tuple[int, ...]:
    """Mode bermain interaktif di terminal menggunakan WASD + Hint AI + Undo."""
    board = start_board
    history: List[Tuple[int, ...]] = []
    moves = 0

    opt_res = solvers.solve(board, "astar_manhattan") if core.is_solvable(board) else None
    opt_steps = len(opt_res.steps) if (opt_res and opt_res.solved) else None

    print("\n--- MODE MAIN MANUAL ---")
    print("Kontrol: [W] Atas  [S] Bawah  [A] Kiri  [D] Kanan")
    print("         [H] Saran AI (A*)  [Z] Undo  [R] Acak Baru  [Q] Kembali ke Menu")
    if opt_steps is not None:
        print(f"Target optimal A* untuk papan ini: {opt_steps} langkah.")

    while True:
        print_board_status(board, moves)

        if core.is_goal(board):
            print(f"\nSELAMAT! Puzzle selesai dalam {moves} langkah.")
            if opt_steps is not None:
                diff = moves - opt_steps
                rank = "S (Optimal!)" if diff <= 0 else "A" if diff <= 4 else "B" if diff <= 10 else "C"
                print(f"Target Optimal A*: {opt_steps} langkah | Peringkat Efisiensi: {rank}")
            return board

        cmd = input("\nPerintah (W/A/S/D/H/Z/R/Q): ").strip().lower()
        if cmd == "q":
            return board
        if cmd == "r":
            board = core.generate_solvable_board(24)
            history.clear()
            moves = 0
            opt_res = solvers.solve(board, "astar_manhattan")
            opt_steps = len(opt_res.steps) if opt_res.solved else None
            print(f"Papan baru diacak (optimal A*: {opt_steps} langkah).")
            continue
        if cmd == "z":
            if history:
                board = history.pop()
                moves = max(0, moves - 1)
                print("Undo berhasil.")
            else:
                print("Belum ada langkah untuk di-undo.")
            continue
        if cmd == "h":
            if not core.is_solvable(board):
                print("Papan tidak dapat diselesaikan (inversi ganjil).")
                continue
            hint_res = solvers.solve(board, "astar_manhattan")
            if hint_res.solved and hint_res.steps:
                _, tile, direction = hint_res.steps[0]
                print(
                    f"Saran A*: Geser tile {tile} ke {direction} "
                    f"(sisa {len(hint_res.steps)} langkah optimal)."
                )
            continue

        moved = core.move_by_key(board, cmd)
        if moved is None:
            print("Gerakan tidak valid! Gunakan W/A/S/D sesuai tile yang bersebelahan dengan ruang kosong.")
            continue

        history.append(board)
        board, tile = moved
        moves += 1
        print(f"-> Menggeser tile {tile}.")


def run_single_solver(board: Tuple[int, ...]) -> Tuple[int, ...]:
    """Menjalankan 1 algoritma pilihan user dan menampilkan solusi langkah demi langkah."""
    print("\n--- PILIH ALGORITMA AI SOLVER ---")
    options = {
        "1": "astar_manhattan",
        "2": "astar_misplaced",
        "3": "greedy_manhattan",
        "4": "bfs",
    }
    for k, aid in options.items():
        name, formula, opt = solvers.ALGORITHMS[aid]
        opt_text = "Optimal" if opt else "Non-Optimal"
        print(f"  {k}. {name:<14} | {formula:<26} | {opt_text}")

    pick = input("Pilih algoritma (1-4, default 1): ").strip() or "1"
    alg_id = options.get(pick, "astar_manhattan")
    result = solvers.solve(board, alg_id)

    print(f"\nHasil {result.algorithm}:")
    if not result.solved:
        print(f"  Status : GAGAL ({result.reason})")
        print(f"  Node   : {result.nodes_expanded:,} | Waktu: {result.time_ms:.2f} ms")
        return board

    print(f"  Status          : SELESAI")
    print(f"  Panjang Langkah : {len(result.steps)}")
    print(f"  Node Diekspansi : {result.nodes_expanded:,}")
    print(f"  Frontier Maks   : {result.max_frontier:,}")
    print(f"  Waktu Eksekusi  : {result.time_ms:.2f} ms")

    if not result.steps:
        print("  Papan sudah berada pada posisi Goal.")
        return board

    show = input("\nTampilkan animasi langkah solusi di terminal? (y/n, default y): ").strip().lower()
    if show in ("", "y", "ya"):
        delay_in = input("Jeda per langkah dalam detik (default 0.35, 0 = cetak langsung): ").strip()
        try:
            delay = max(0.0, float(delay_in)) if delay_in else 0.35
        except ValueError:
            delay = 0.35

        for idx, (step_board, tile, direction) in enumerate(result.steps, start=1):
            print(f"\nLangkah {idx}/{len(result.steps)}: Geser tile {tile} ke {direction}")
            print(core.format_board(step_board))
            if delay > 0:
                time.sleep(delay)
        return result.steps[-1][0]

    return board


def run_comparison(board: Tuple[int, ...]) -> None:
    """Membandingkan 4 algoritma secara langsung pada papan aktif."""
    print("\n--- PERBANDINGAN 4 ALGORITMA PADA PAPAN AKTIF ---")
    print(f"State diuji: {list(board)}")

    if not core.is_solvable(board):
        print("Papan memiliki inversi ganjil (tidak dapat diselesaikan). Pilih preset solvable terlebih dahulu.")
        return

    results = solvers.compare_all(board)
    opt_len = len(results["astar_manhattan"].steps) if results["astar_manhattan"].solved else None

    print()
    print(f"{'Algoritma':<16} {'Status':<10} {'Langkah':>8} {'Optimal':<10} {'Node':>10} {'Frontier':>10} {'Waktu (ms)':>11}")
    print("-" * 80)
    for res in results.values():
        status = "Selesai" if res.solved else "Batas Node"
        steps_s = str(len(res.steps)) if res.solved else "-"
        if res.solved and opt_len is not None:
            opt_s = "Ya" if len(res.steps) == opt_len else f"+{len(res.steps) - opt_len}"
        else:
            opt_s = "-"
        print(
            f"{res.algorithm:<16} {status:<10} {steps_s:>8} {opt_s:<10} "
            f"{res.nodes_expanded:>10,} {res.max_frontier:>10,} {res.time_ms:>11.2f}"
        )


def run_batch_menu() -> None:
    """Menjalankan Batch Problem Solver untuk membuktikan kapasitas penyelesaian banyak problem."""
    print("\n--- BATCH PROBLEM SOLVER & KAPASITAS RUANG MASALAH ---")
    print(f"Total Permutasi 8-Puzzle (9!)       : {core.TOTAL_PERMUTATIONS:,}")
    print(f"Total Problem Solvable (9! / 2)     : {core.TOTAL_SOLVABLE_STATES:,} (semua inversi genap)")
    print(f"Langkah Optimal Maksimum            : {core.GODS_NUMBER} (God's Number)")

    raw_n = input("\nJumlah puzzle acak unik untuk diuji (default 25): ").strip()
    try:
        count = max(1, min(200, int(raw_n))) if raw_n else 25
    except ValueError:
        count = 25

    print("Tingkat acakan: [1] Mudah (12)  [2] Menengah (24)  [3] Sulit (45)  [4] Seragam 181.440 State")
    diff = input("Pilih tingkat acakan (1-4, default 2): ").strip() or "2"
    walk_map = {"1": 12, "2": 24, "3": 45, "4": None}
    walk_steps = walk_map.get(diff, 24)

    print(f"\nMenjalankan 4 algoritma pada {count} puzzle acak unik...")
    summaries = solvers.run_batch_benchmark(count=count, walk_steps=walk_steps)

    print()
    print(f"{'Algoritma':<15} {'Berhasil':<14} {'Optimal':>9} {'Avg Langkah':>12} {'Avg Node':>10} {'Avg Waktu':>11} {'Max Depth':>10}")
    print("-" * 86)
    for s in summaries:
        solved_str = f"{s['solved']}/{s['total']} ({s['success_rate']:.0f}%)"
        print(
            f"{s['name']:<15} {solved_str:<14} {s['optimal_rate']:>8.1f}% "
            f"{s['avg_steps']:>12.2f} {s['avg_nodes']:>10,.0f} "
            f"{s['avg_time_ms']:>9.2f} ms {s['max_depth']:>10}"
        )


def choose_preset_or_custom() -> Tuple[int, ...]:
    """Memilih preset terkurasi atau memasukkan state custom 9 angka."""
    print("\n--- PILIH PRESET ATAU INPUT CUSTOM ---")
    for key, (label, b) in core.PRESETS.items():
        print(f"  {key}. {label:<46} {list(b)}")
    print("  6. Acak papan baru (dijamin solvable)")
    print("  7. Input state manual (contoh: 7 2 4 5 0 6 8 3 1)")

    pick = input("Pilihan (1-7): ").strip()
    if pick in core.PRESETS:
        label, b = core.PRESETS[pick]
        print(f"Preset dimuat: {label}")
        return b
    if pick == "6":
        b = core.generate_solvable_board(24)
        print("Papan acak solvable dibuat.")
        return b
    if pick == "7":
        raw = input("Masukkan 9 angka (0 = ruang kosong): ")
        board, err = core.parse_board_input(raw)
        if err or board is None:
            print(f"Input tidak valid: {err}")
            return core.PRESETS["2"][1]
        return board

    print("Pilihan tidak dikenal, kembali ke papan saat ini.")
    return core.PRESETS["2"][1]


def main() -> None:
    current_board = core.PRESETS["2"][1]  # Default: Preset Menengah (14 langkah optimal)
    print_header()

    while True:
        print_board_status(current_board)
        print("\nMENU UTAMA:")
        print("  1. Main Manual (WASD + Saran AI + Undo)")
        print("  2. Pecahkan dengan AI Solver (A* / Greedy / BFS)")
        print("  3. Bandingkan 4 Algoritma pada Papan Ini")
        print("  4. Batch Problem Solver (Uji Banyak Puzzle Acak)")
        print("  5. Ganti Papan (Preset / Acak / Input Custom)")
        print("  0. Keluar")

        choice = ask("\nPilih menu (0-5): ")
        if choice == "1":
            current_board = play_interactive(current_board)
        elif choice == "2":
            current_board = run_single_solver(current_board)
        elif choice == "3":
            run_comparison(current_board)
        elif choice == "4":
            run_batch_menu()
        elif choice == "5":
            current_board = choose_preset_or_custom()
        elif choice == "0":
            print("Terima kasih telah menggunakan 8-Puzzle AI Lab!")
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 5.")


if __name__ == "__main__":
    main()
