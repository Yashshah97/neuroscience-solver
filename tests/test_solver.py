import unittest
from neuroscience_solver import solver

class TestSolver(unittest.TestCase):

    def test_constraint(self):
        constraint = solver.Constraint('test', 1.0)
        self.assertEqual(constraint.id, 'test')
        self.assertEqual(constraint.value, 1.0)

    def test_strategy(self):
        class TestStrategy(solver.Strategy):
            def solve(self, value: float) -> float:
                return value * 2

        strategy = TestStrategy()
        solution = strategy.solve(10)
        self.assertEqual(solution, 20)

    def test_solver(self):
        solver_obj = solver.Solver()
        strategy = solver.Strategy()
        solver_obj.add_strategy('test', strategy)
        constraint = solver.Constraint('test', 1.0)
        solutions = solver_obj.solve([constraint])
        self.assertEqual(solutions['test'], 1.0)

if __name__ == '__main__':
    unittest.main()
