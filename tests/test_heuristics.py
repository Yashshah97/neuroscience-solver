import unittest
from neuroscience_solver import heuristics

class TestHeuristics(unittest.TestCase):

    def test_first_fit_heuristic(self):
        constraints = [('a', 'x'), ('b', 'y'), ('a', 'z')]
        heuristic = heuristics.FirstFitHeuristic()
        solution = heuristic.solve(constraints)
        self.assertEqual(solution, {'a': 'x', 'b': 'y'})

    def test_last_fit_heuristic(self):
        constraints = [('a', 'x'), ('b', 'y'), ('a', 'z')]
        heuristic = heuristics.LastFitHeuristic()
        solution = heuristic.solve(constraints)
        self.assertEqual(solution, {'a': 'z', 'b': 'y'})

    def test_random_heuristic(self):
        constraints = [('a', 'x'), ('b', 'y'), ('c', 'z')]
        import random
        random.seed(0)  # ensure reproducibility
        heuristic = heuristics.RandomHeuristic()
        solution1 = heuristic.solve(constraints)
        self.assertEqual(len(solution1), len(constraints))
        random.seed(0)  # reset seed for second run
        solution2 = heuristic.solve(constraints)
        self.assertEqual(len(solution2), len(constraints))

if __name__ == '__main__':
    unittest.main()
