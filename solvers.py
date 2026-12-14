"""
Multi-Algorithm AI Solvers & Batch Benchmark untuk 8-Puzzle
Menyediakan 4 algoritma pencarian:
  1. A* (Manhattan Distance)   - Informed Search, Optimal, Tercepat
  2. A* (Misplaced Tiles)      - Informed Search, Optimal
  3. Greedy Best-First Search  - Informed Search, Cepat, Non-Optimal
  4. Breadth-First Search      - Uninformed Search, Optimal
"""

from collections import deque
from dataclasses import dataclass, field
import heapq
import time
from typing import Callable, Dict, List, Optional, Tuple

import puzzle as core


@dataclass
class SolveResult:
    algorithm: str
    solved: bool
    solvable: bool
    steps: List[Tuple[Tuple[int, ...], int, str]] = field(default_factory=list)
    nodes_expanded: int = 0
    max_frontier: int = 0
    time_ms: float = 0.0
    reason: str = ""


ALGORITHMS = {
    "astar_manhattan": ("A* Manhattan", "f(n) = g(n) + h_manhattan(n)", True),
    "astar_misplaced": ("A* Misplaced", "f(n) = g(n) + h_hamming(n)", True),
    "greedy_manhattan": ("Greedy BFS", "f(n) = h_manhattan(n)", False),
    "bfs": ("BFS", "FIFO Queue (Uninformed)", True),
}


def _reconstruct_path(
    came_from: Dict[Tuple[int, ...], Tuple[Optional[Tuple[int, ...]], int, str]],
    goal_board: Tuple[int, ...],
) -> List[Tuple[Tuple[int, ...], int, str]]:
    path = []
    cursor = goal_board
    while True:
        parent, tile, direction = came_from[cursor]
        if parent is None:
            break
        path.append((cursor, tile, direction))
        cursor = parent
    path.reverse()
    return path


def solve_astar(
    start: Tuple[int, ...],
    heuristic: Callable[[Tuple[int, ...]], int],
    alg_name: str,
    max_nodes: int = 250_000,
) -> SolveResult:
    """Algoritma A* (A-Star) menggunakan Min-Heap (heapq)."""
    t0 = time.perf_counter()

    if not core.is_solvable(start):
        return SolveResult(
            algorithm=alg_name,
            solved=False,
            solvable=False,
            time_ms=(time.perf_counter() - t0) * 1000,
            reason="Inversi ganjil: papan tidak dapat diselesaikan.",
        )

    if core.is_goal(start):
        return SolveResult(algorithm=alg_name, solved=True, solvable=True, max_frontier=1)

    start_h = heuristic(start)
    order = 0
    # Heap item: (f, h, order, g, board)
    open_heap = [(start_h, start_h, order, 0, start)]
    best_g: Dict[Tuple[int, ...], int] = {start: 0}
    came_from: Dict[Tuple[int, ...], Tuple[Optional[Tuple[int, ...]], int, str]] = {
        start: (None, 0, "")
    }

    nodes_expanded = 0
    max_frontier = 1

    while open_heap:
        _, _, _, g, current = heapq.heappop(open_heap)

        if g > best_g[current]:
            continue

        if current == core.GOAL_STATE:
            return SolveResult(
                algorithm=alg_name,
                solved=True,
                solvable=True,
                steps=_reconstruct_path(came_from, current),
                nodes_expanded=nodes_expanded,
                max_frontier=max_frontier,
                time_ms=(time.perf_counter() - t0) * 1000,
            )

        nodes_expanded += 1
        if nodes_expanded > max_nodes:
            return SolveResult(
                algorithm=alg_name,
                solved=False,
                solvable=True,
                nodes_expanded=nodes_expanded,
                max_frontier=max_frontier,
                time_ms=(time.perf_counter() - t0) * 1000,
                reason=f"Batas eksplorasi {max_nodes:,} node tercapai.",
            )

        next_g = g + 1
        for nb_board, moved_tile, direction in core.get_neighbors(current):
            if next_g < best_g.get(nb_board, 10**9):
                best_g[nb_board] = next_g
                came_from[nb_board] = (current, moved_tile, direction)
                h = heuristic(nb_board)
                order += 1
                heapq.heappush(open_heap, (next_g + h, h, order, next_g, nb_board))

        if len(open_heap) > max_frontier:
            max_frontier = len(open_heap)

    return SolveResult(
        algorithm=alg_name,
        solved=False,
        solvable=False,
        nodes_expanded=nodes_expanded,
        max_frontier=max_frontier,
        time_ms=(time.perf_counter() - t0) * 1000,
        reason="Ruang state habis.",
    )


def solve_greedy(start: Tuple[int, ...], max_nodes: int = 150_000) -> SolveResult:
    """Greedy Best-First Search: f(n) = h_manhattan(n)."""
    t0 = time.perf_counter()

    if not core.is_solvable(start):
        return SolveResult(
            algorithm="Greedy BFS",
            solved=False,
            solvable=False,
            time_ms=(time.perf_counter() - t0) * 1000,
            reason="Inversi ganjil: papan tidak dapat diselesaikan.",
        )

    if core.is_goal(start):
        return SolveResult(algorithm="Greedy BFS", solved=True, solvable=True, max_frontier=1)

    order = 0
    open_heap = [(core.manhattan_distance(start), order, start)]
    visited = {start}
    came_from: Dict[Tuple[int, ...], Tuple[Optional[Tuple[int, ...]], int, str]] = {
        start: (None, 0, "")
    }

    nodes_expanded = 0
    max_frontier = 1

    while open_heap:
        _, _, current = heapq.heappop(open_heap)
        if current == core.GOAL_STATE:
            return SolveResult(
                algorithm="Greedy BFS",
                solved=True,
                solvable=True,
                steps=_reconstruct_path(came_from, current),
                nodes_expanded=nodes_expanded,
                max_frontier=max_frontier,
                time_ms=(time.perf_counter() - t0) * 1000,
            )

        nodes_expanded += 1
        if nodes_expanded > max_nodes:
            return SolveResult(
                algorithm="Greedy BFS",
                solved=False,
                solvable=True,
                nodes_expanded=nodes_expanded,
                max_frontier=max_frontier,
                time_ms=(time.perf_counter() - t0) * 1000,
                reason=f"Batas eksplorasi {max_nodes:,} node tercapai.",
            )

        for nb_board, moved_tile, direction in core.get_neighbors(current):
            if nb_board not in visited:
                visited.add(nb_board)
                came_from[nb_board] = (current, moved_tile, direction)
                order += 1
                heapq.heappush(open_heap, (core.manhattan_distance(nb_board), order, nb_board))

        if len(open_heap) > max_frontier:
            max_frontier = len(open_heap)

    return SolveResult(algorithm="Greedy BFS", solved=False, solvable=False, reason="Tidak ditemukan.")


def solve_bfs(start: Tuple[int, ...], max_nodes: int = 120_000) -> SolveResult:
    """Breadth-First Search (Uninformed Search) menggunakan collections.deque."""
    t0 = time.perf_counter()

    if not core.is_solvable(start):
        return SolveResult(
            algorithm="BFS",
            solved=False,
            solvable=False,
            time_ms=(time.perf_counter() - t0) * 1000,
            reason="Inversi ganjil: papan tidak dapat diselesaikan.",
        )

    if core.is_goal(start):
        return SolveResult(algorithm="BFS", solved=True, solvable=True, max_frontier=1)

    queue = deque([start])
    visited = {start}
    came_from: Dict[Tuple[int, ...], Tuple[Optional[Tuple[int, ...]], int, str]] = {
        start: (None, 0, "")
    }

    nodes_expanded = 0
    max_frontier = 1

    while queue:
        current = queue.popleft()
        nodes_expanded += 1

        if nodes_expanded > max_nodes:
            return SolveResult(
                algorithm="BFS",
                solved=False,
                solvable=True,
                nodes_expanded=nodes_expanded,
                max_frontier=max_frontier,
                time_ms=(time.perf_counter() - t0) * 1000,
                reason=f"Batas eksplorasi BFS ({max_nodes:,} node) tercapai pada kasus dalam.",
            )

        for nb_board, moved_tile, direction in core.get_neighbors(current):
            if nb_board in visited:
                continue
            visited.add(nb_board)
            came_from[nb_board] = (current, moved_tile, direction)

            if nb_board == core.GOAL_STATE:
                return SolveResult(
                    algorithm="BFS",
                    solved=True,
                    solvable=True,
                    steps=_reconstruct_path(came_from, nb_board),
                    nodes_expanded=nodes_expanded,
                    max_frontier=max_frontier,
                    time_ms=(time.perf_counter() - t0) * 1000,
                )
            queue.append(nb_board)

        if len(queue) > max_frontier:
            max_frontier = len(queue)

    return SolveResult(algorithm="BFS", solved=False, solvable=False, reason="Tidak ditemukan.")


def solve(board: Tuple[int, ...], alg_id: str = "astar_manhattan", max_nodes: Optional[int] = None) -> SolveResult:
    if alg_id == "astar_manhattan":
        return solve_astar(board, core.manhattan_distance, "A* Manhattan", max_nodes or 250_000)
    if alg_id == "astar_misplaced":
        return solve_astar(board, core.misplaced_tiles, "A* Misplaced", max_nodes or 180_000)
    if alg_id == "greedy_manhattan":
        return solve_greedy(board, max_nodes or 150_000)
    if alg_id == "bfs":
        return solve_bfs(board, max_nodes or 100_000)
    raise ValueError(f"Algoritma tidak dikenal: {alg_id}")


def compare_all(board: Tuple[int, ...]) -> Dict[str, SolveResult]:
    """Menjalankan keempat algoritma pada satu papan untuk perbandingan langsung."""
    return {
        "astar_manhattan": solve(board, "astar_manhattan", 250_000),
        "astar_misplaced": solve(board, "astar_misplaced", 180_000),
        "greedy_manhattan": solve(board, "greedy_manhattan", 150_000),
        "bfs": solve(board, "bfs", 100_000),
    }


def run_batch_benchmark(count: int = 25, walk_steps: Optional[int] = 24) -> List[Dict]:
    """
    Menguji kemampuan solver menyelesaikan banyak problem 8-Puzzle acak unik sekaligus.
    """
    boards = []
    seen = set()
    while len(boards) < count:
        b = core.generate_solvable_board(walk_steps)
        if b not in seen:
            seen.add(b)
            boards.append(b)

    alg_ids = ["astar_manhattan", "astar_misplaced", "greedy_manhattan", "bfs"]
    acc = {
        aid: {
            "name": ALGORITHMS[aid][0],
            "solved": 0,
            "optimal_hits": 0,
            "steps": 0,
            "nodes": 0,
            "time_ms": 0.0,
            "max_depth": 0,
        }
        for aid in alg_ids
    }

    for board in boards:
        base = solve(board, "astar_manhattan", 250_000)
        opt_len = len(base.steps) if base.solved else None

        for aid in alg_ids:
            res = base if aid == "astar_manhattan" else solve(
                board, aid, 90_000 if aid == "bfs" else 150_000
            )
            entry = acc[aid]
            if res.solved:
                entry["solved"] += 1
                entry["steps"] += len(res.steps)
                entry["nodes"] += res.nodes_expanded
                entry["time_ms"] += res.time_ms
                entry["max_depth"] = max(entry["max_depth"], len(res.steps))
                if opt_len is not None and len(res.steps) == opt_len:
                    entry["optimal_hits"] += 1

    summaries = []
    for aid in alg_ids:
        e = acc[aid]
        s = e["solved"]
        summaries.append(
            {
                "name": e["name"],
                "total": count,
                "solved": s,
                "success_rate": (s / count) * 100 if count else 0.0,
                "optimal_rate": (e["optimal_hits"] / s) * 100 if s else 0.0,
                "avg_steps": e["steps"] / s if s else 0.0,
                "avg_nodes": e["nodes"] / s if s else 0.0,
                "avg_time_ms": e["time_ms"] / s if s else 0.0,
                "max_depth": e["max_depth"],
            }
        )
    return summaries
