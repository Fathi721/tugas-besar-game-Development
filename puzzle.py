"""
Core 8-Puzzle Engine (Python Standard Library Only)
Representasi state menggunakan tuple berisi 9 angka (0..8), dengan 0 sebagai ruang kosong.
"""

import random
from typing import Dict, List, Optional, Tuple

GOAL_STATE: Tuple[int, ...] = (1, 2, 3, 4, 5, 6, 7, 8, 0)
TOTAL_PERMUTATIONS = 362_880      # 9!
TOTAL_SOLVABLE_STATES = 181_440   # 9! / 2 (hanya inversi genap yang solvable)
GODS_NUMBER = 31                  # Langkah optimal maksimum untuk 8-Puzzle

# Posisi target (row, col) untuk setiap angka tile 1..8
GOAL_POSITIONS: Dict[int, Tuple[int, int]] = {
    val: (idx // 3, idx % 3) for idx, val in enumerate(GOAL_STATE)
}

# Preset papan uji dengan panjang solusi optimal terverifikasi
PRESETS: Dict[str, Tuple[str, Tuple[int, ...]]] = {
    "1": ("Mudah (6 langkah optimal)", (1, 2, 3, 8, 0, 5, 4, 7, 6)),
    "2": ("Menengah (14 langkah optimal)", (0, 3, 8, 1, 4, 5, 7, 2, 6)),
    "3": ("Sulit (20 langkah optimal)", (7, 2, 4, 5, 0, 6, 8, 3, 1)),
    "4": ("Ekstrem / God's Number (31 langkah optimal)", (8, 6, 7, 2, 5, 4, 3, 0, 1)),
    "5": ("Tidak Dapat Diselesaikan (Inversi Ganjil)", (1, 2, 3, 4, 5, 6, 8, 7, 0)),
}


def is_goal(board: Tuple[int, ...]) -> bool:
    return board == GOAL_STATE


def count_inversions(board: Tuple[int, ...]) -> int:
    """Menghitung jumlah pasangan (i < j) dengan board[i] > board[j], mengabaikan 0."""
    tiles = [x for x in board if x != 0]
    inversions = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inversions += 1
    return inversions


def is_solvable(board: Tuple[int, ...]) -> bool:
    """Pada grid 3x3 (lebar ganjil), state solvable jika dan hanya jika inversi GENAP."""
    return count_inversions(board) % 2 == 0


def manhattan_distance(board: Tuple[int, ...]) -> int:
    """Heuristik 1: Total jarak vertikal + horizontal setiap tile ke posisi goal."""
    total = 0
    for idx, val in enumerate(board):
        if val == 0:
            continue
        r, c = divmod(idx, 3)
        gr, gc = GOAL_POSITIONS[val]
        total += abs(r - gr) + abs(c - gc)
    return total


def misplaced_tiles(board: Tuple[int, ...]) -> int:
    """Heuristik 2 (Hamming): Jumlah tile (selain 0) yang belum di posisi goal."""
    return sum(1 for i, val in enumerate(board) if val != 0 and val != GOAL_STATE[i])


def get_neighbors(board: Tuple[int, ...]) -> List[Tuple[Tuple[int, ...], int, str]]:
    """
    Menghasilkan daftar state tetangga yang valid: (next_board, moved_tile, arah_tile).
    """
    zero_idx = board.index(0)
    zr, zc = divmod(zero_idx, 3)
    neighbors = []

    # (dr, dc) adalah posisi tile yang akan digeser masuk ke ruang kosong
    moves = [
        (1, 0, "Atas"),    # Tile di bawah 0 bergeser ke Atas
        (-1, 0, "Bawah"),  # Tile di atas 0 bergeser ke Bawah
        (0, 1, "Kiri"),    # Tile di kanan 0 bergeser ke Kiri
        (0, -1, "Kanan"),  # Tile di kiri 0 bergeser ke Kanan
    ]

    for dr, dc, label in moves:
        nr, nc = zr + dr, zc + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            swap_idx = nr * 3 + nc
            next_list = list(board)
            moved_tile = next_list[swap_idx]
            next_list[zero_idx], next_list[swap_idx] = moved_tile, 0
            neighbors.append((tuple(next_list), moved_tile, label))

    return neighbors


def move_by_key(board: Tuple[int, ...], key: str) -> Optional[Tuple[Tuple[int, ...], int]]:
    """
    Menggeser tile berdasarkan input WASD:
    W = geser tile ke atas, S = ke bawah, A = ke kiri, D = ke kanan.
    """
    key_map = {"w": (1, 0), "s": (-1, 0), "a": (0, 1), "d": (0, -1)}
    delta = key_map.get(key.lower())
    if not delta:
        return None

    zero_idx = board.index(0)
    zr, zc = divmod(zero_idx, 3)
    tr, tc = zr + delta[0], zc + delta[1]
    if not (0 <= tr < 3 and 0 <= tc < 3):
        return None

    swap_idx = tr * 3 + tc
    next_list = list(board)
    moved_tile = next_list[swap_idx]
    next_list[zero_idx], next_list[swap_idx] = moved_tile, 0
    return tuple(next_list), moved_tile


def generate_solvable_board(walk_steps: Optional[int] = 24) -> Tuple[int, ...]:
    """
    Membangkitkan papan acak yang dijamin solvable.
    - Jika walk_steps diisi: random walk tanpa mundur langsung dari GOAL_STATE.
    - Jika walk_steps is None: permutasi acak seragam dari 181.440 state solvable.
    """
    if walk_steps is not None:
        current = GOAL_STATE
        prev = None
        for _ in range(walk_steps):
            candidates = [nb for nb, _, _ in get_neighbors(current) if nb != prev]
            prev = current
            current = random.choice(candidates)
        return current if current != GOAL_STATE else generate_solvable_board(walk_steps)

    arr = list(GOAL_STATE)
    random.shuffle(arr)
    board = tuple(arr)
    if not is_solvable(board):
        # Tukar 2 tile non-zero pertama agar paritas inversi menjadi genap
        i1 = 0 if arr[0] != 0 else 2
        i2 = 1 if arr[1] != 0 else 2
        arr[i1], arr[i2] = arr[i2], arr[i1]
        board = tuple(arr)
    return board if board != GOAL_STATE else generate_solvable_board(None)


def parse_board_input(raw: str) -> Tuple[Optional[Tuple[int, ...]], str]:
    """Mem-parsing input user seperti '1 2 3 4 5 6 7 8 0' atau '123456780'."""
    cleaned = raw.strip()
    if len(cleaned) == 9 and cleaned.isdigit():
        tokens = [int(ch) for ch in cleaned]
    else:
        parts = cleaned.replace(",", " ").split()
        if len(parts) != 9 or not all(p.isdigit() for p in parts):
            return None, "Masukkan tepat 9 angka antara 0 sampai 8."
        tokens = [int(p) for p in parts]

    if set(tokens) != set(range(9)):
        return None, "Angka 0 sampai 8 harus masing-masing muncul tepat satu kali."
    return tuple(tokens), ""


def format_board(board: Tuple[int, ...]) -> str:
    """Merender papan 3x3 dalam format ASCII rapi untuk terminal."""
    lines = ["+---+---+---+"]
    for row in range(3):
        cells = []
        for col in range(3):
            val = board[row * 3 + col]
            cells.append("   " if val == 0 else f" {val} ")
        lines.append("|" + "|".join(cells) + "|")
        lines.append("+---+---+---+")
    return "\n".join(lines)
