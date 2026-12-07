import unittest
from neuroscience_solver import tests

class TestTestModule(unittest.TestCase):
    def test_test_creation(self) -> None:
        """Test creation of a solver instance."""
        solver = tests.TestSolver()
        self.assertIsNotNone(solver)

    def test_frozen_instance_error(self) -> None:
        """Test that FrozenInstanceError is raised when trying to modify a frozen instance."""
        immutable_class = tests.TestFrozenInstanceError.ImmortalClass
        with self.assertRaises(FrozenInstanceError):
            immutable_class(1).value = 2

if __name__ == "__main__":
    unittest.main(argv=[__file__])
