"""Smoke tests for datasets."""
import unittest

from neuroscience_solver import datasets


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(datasets, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(datasets) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
