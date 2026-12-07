import unittest
from neuroscience_solver import datasets

class TestDatasets(unittest.TestCase):

    def test_load_csv_dataset(self):
        filename = 'test.csv'
        with open(filename, 'w') as f:
            writer = csv.writer(f)
            writer.writerow([1.0, 2.0])
            writer.writerow([3.0, 4.0])

        data = datasets.load_csv_dataset(filename)
        self.assertEqual(data, [[1.0, 2.0], [3.0, 4.0]])

    def test_load_dataset(self):
        filename = 'test.csv'
        with open(filename, 'w') as f:
            writer = csv.writer(f)
            writer.writerow([1.0, 2.0])
            writer.writerow([3.0, 4.0])

        x, y = datasets.load_dataset(filename)
        self.assertEqual(x, [1.0, 3.0])
        self.assertEqual(y, [2.0, 4.0])

    def test_split_dataset(self):
        data = [1.0, 2.0, 3.0, 4.0]
        labels = [5.0, 6.0, 7.0, 8.0]
        x_train, y_train, x_test, y_test = datasets.split_dataset(data, labels, test_size=0.5)
        self.assertEqual(x_train, [1.0, 2.0])
        self.assertEqual(y_train, [5.0, 6.0])
        self.assertEqual(x_test, [3.0, 4.0])
        self.assertEqual(y_test, [7.0, 8.0])

if __name__ == '__main__':
    unittest.main()
