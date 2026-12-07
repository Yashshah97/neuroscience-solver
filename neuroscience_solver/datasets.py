"""
Functions for loading and manipulating neural signal datasets.

This module provides functions to load and manipulate neural signal datasets.
It is designed to be used with the Neuroscience Constraint Solver.
"""

import csv
from typing import List, Tuple

def load_csv_dataset(filename: str) -> List[List[float]]:
    """
    Loads a CSV file into a list of lists.

    Args:
        filename (str): The path to the CSV file.

    Returns:
        List[List[float]]: A 2D list where each sublist contains a row from the CSV file.
    """
    with open(filename, 'r') as f:
        reader = csv.reader(f)
        return [[float(val) for val in row] for row in reader]

def load_dataset(filename: str) -> Tuple[List[float], List[float]]:
    """
    Loads a dataset from a CSV file into two separate lists.

    Args:
        filename (str): The path to the CSV file.

    Returns:
        Tuple[List[float], List[float]]: A tuple containing two lists. The first list contains
            the x-values and the second list contains the y-values.
    """
    data = load_csv_dataset(filename)
    return [row[0] for row in data], [row[1] for row in data]

def split_dataset(data: List[float], labels: List[float], test_size: float) -> Tuple[List[float], List[float], List[float], List[float]]:
    """
    Splits a dataset into training and testing sets.

    Args:
        data (List[float]): The x-values of the dataset.
        labels (List[float]): The y-values of the dataset.
        test_size (float): The proportion of the dataset to use for testing.

    Returns:
        Tuple[List[float], List[float], List[float], List[float]]: A tuple containing four lists.
            The first two lists contain the training data and labels, respectively. The last two
            lists contain the testing data and labels, respectively.
    """
    split_index = int(len(data) * (1 - test_size))
    return data[:split_index], labels[:split_index], data[split_index:], labels[split_index:]
