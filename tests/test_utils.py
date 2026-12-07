import unittest
from neuroscience_solver import utils

class TestUtils(unittest.TestCase):
    def test_is_iterable(self):
        self.assertTrue(utils.is_iterable([1, 2, 3]))
        self.assertFalse(utils.is_iterable(123))

    def test_flatten(self):
        nested_list = [[1, 2], [3, 4]]
        self.assertEqual(utils.flatten(nested_list), [1, 2, 3, 4])

    def test_memoize(self):
        @utils.memoize
        def add(a, b):
            return a + b

        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(2, 3), 5)

    def test_unique(self):
        iterable = [1, 2, 2, 3, 4, 4]
        self.assertEqual(utils.unique(iterable), [1, 2, 3, 4])

    def test_product(self):
        iterables = [[1, 2], ['a', 'b']]
        self.assertEqual(len(utils.product(*iterables)), 4)

    def test_group_by(self):
        iterable = [{'name': 'John'}, {'name': 'Jane'}, {'name': 'John'}]
        key_func = lambda x: x['name']
        self.assertEqual(len(utils.group_by(iterable, key_func)), 2)
