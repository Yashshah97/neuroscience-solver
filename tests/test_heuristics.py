"""Smoke tests for heuristics."""
import unittest

from neuroscience_solver import heuristics


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(heuristics, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(heuristics) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
