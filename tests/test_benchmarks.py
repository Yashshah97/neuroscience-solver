import unittest
from neuroscience_solver import benchmarks

class TestBenchmarks(unittest.TestCase):
    def test_generate_random_instance(self):
        instance = benchmarks.generate_random_instance(10)
        self.assertEqual(len(instance['variables']), 10)
        self.assertEqual(len(instance['constraints']), 10)
        for constraint in instance['constraints']:
            self.assertEqual(len(constraint), 10)

    def test_benchmark_heuristic(self):
        class MySolver:
            def solve(self, instance, strategy=None):
                pass

        solver = MySolver()
        time_taken = benchmarks.benchmark_heuristic(solver, 10)
        self.assertGreater(time_taken, 0)

if __name__ == "__main__":
    unittest.main()
