"""
Miscellaneous utility functions used throughout the project.

This module contains various helper functions that are used in multiple places
across the project. These functions should be kept as simple and general-purpose
as possible to avoid tight coupling with other parts of the codebase.
"""

def is_iterable(obj):
    """
    Check if an object is iterable.

    Args:
        obj: The object to check.

    Returns:
        bool: True if the object is iterable, False otherwise.
    """
    return isinstance(obj, (list, tuple, dict, set))

def flatten(iterable):
    """
    Flatten a nested iterable into a one-level list.

    Args:
        iterable: The iterable to flatten.

    Returns:
        list: A flat list containing all elements from the input iterable.
    """
    result = []
    for item in iterable:
        if is_iterable(item):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

def memoize(func):
    """
    Memoization decorator to cache function results.

    Args:
        func: The function to memoize.

    Returns:
        callable: A memoized version of the input function.
    """
    cache = dict()

    def wrapper(*args):
        key = str(args)
        if key not in cache:
            cache[key] = func(*args)
        return cache[key]

    return wrapper

def unique(iterable, key=None):
    """
    Return a list of unique elements from the input iterable.

    Args:
        iterable: The iterable to process.
        key (callable): An optional function to extract the comparison key
            from each element. Defaults to None.

    Returns:
        list: A list containing all unique elements from the input iterable,
            in their original order.
    """
    seen = set()
    result = []
    for item in iterable:
        if key is not None:
            item_key = key(item)
        else:
            item_key = item
        if item_key not in seen:
            seen.add(item_key)
            result.append(item)
    return result

def product(*iterables):
    """
    Compute the cartesian product of multiple iterables.

    Args:
        *iterables: The input iterables to combine.

    Returns:
        list: A list containing all possible combinations from the input
            iterables.
    """
    if not iterables:
        return [()]
    result = []
    for item in iterables[0]:
        for rest in product(*iterables[1:]):
            result.append((item,) + rest)
    return result

def group_by(iterable, key):
    """
    Group an iterable by a specified key function.

    Args:
        iterable: The input iterable to process.
        key (callable): A function to extract the grouping key from each element.

    Returns:
        dict: A dictionary mapping keys to lists of corresponding elements
            from the input iterable.
    """
    result = {}
    for item in iterable:
        k = key(item)
        if k not in result:
            result[k] = []
        result[k].append(item)
    return result

def chunk(iterable, size):
    """
    Split an iterable into chunks of a specified size.

    Args:
        iterable: The input iterable to process.
        size (int): The desired chunk size.

    Returns:
        list: A list containing all possible chunks from the input iterable.
    """
    return [iterable[i:i + size] for i in range(0, len(iterable), size)]
