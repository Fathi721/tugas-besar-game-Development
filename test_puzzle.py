"""
Automated Unit Tests untuk 8-Puzzle Python CLI
Jalankan dengan: python -m unittest -v test_puzzle.py
"""

import unittest

import puzzle as core
import solvers


class TestEightPuzzle(unittest.TestCase):
    def _assert_valid_path(self, start, steps):
        current = start
        for next_board, tile, _ in steps:
            valid_next = {b for b, t, _ in core.get_neighbors(current) if t == tile}
            self.assertIn(next_board, valid_next)
            current = next_board
        self.assertTrue(core.is_goal(current))

    def test_solvability_detection(self):
        self.assertTrue(core.is_solvable(core.GOAL_STATE))
        self.assertEqual(core.count_inversions(core.PRESETS["5"][1]), 1)
        self.assertFalse(core.is_solvable(core.PRESETS["5"][1]))
        res = solvers.solve(core.PRESETS["5"][1], "astar_manhattan")
        self.assertFalse(res.solved)
        self.assertFalse(res.solvable)

    def test_presets_exact_optimal_depth(self):
        expected = {"1": 6, "2": 14, "3": 20, "4": 31}
        for key, expected_steps in expected.items():
            board = core.PRESETS[key][1]
            res = solvers.solve(board, "astar_manhattan")
            self.assertTrue(res.solved)
            self.assertEqual(len(res.steps), expected_steps)
            self._assert_valid_path(board, res.steps)

    def test_compare_all_four_algorithms_on_medium(self):
        board = core.PRESETS["2"][1]
        results = solvers.compare_all(board)
        for res in results.values():
            self.assertTrue(res.solved)
            self._assert_valid_path(board, res.steps)

        self.assertEqual(len(results["astar_manhattan"].steps), 14)
        self.assertEqual(len(results["astar_misplaced"].steps), 14)
        self.assertEqual(len(results["bfs"].steps), 14)
        self.assertLess(results["astar_manhattan"].nodes_expanded, results["bfs"].nodes_expanded)

    def test_batch_benchmark_25_puzzles(self):
        summaries = solvers.run_batch_benchmark(count=25, walk_steps=20)
        astar = next(s for s in summaries if s["name"] == "A* Manhattan")
        self.assertEqual(astar["solved"], 25)
        self.assertEqual(astar["optimal_rate"], 100.0)


if __name__ == "__main__":
    unittest.main()
