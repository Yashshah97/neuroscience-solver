"""
Module containing pluggable heuristics for the neuroscience constraint solver.

Heuristics are strategies used to find a solution given a set of constraints.
They can be swapped out or combined in various ways to suit different problem domains.
"""

class Heuristic:
    """Base class for all heuristics."""
    
    def __init__(self):
        pass
    
    def solve(self, constraints):
        """
        Solve the given constraints using this heuristic.

        Args:
            constraints (list): List of constraint tuples (variable, value).

        Returns:
            dict: Solution dictionary mapping variables to values.
        """
        raise NotImplementedError


class FirstFitHeuristic(Heuristic):
    """Assigns the first available value to each variable."""
    
    def solve(self, constraints):
        solution = {}
        for var, val in constraints:
            if var not in solution or solution[var] != val:
                solution[var] = val
        return solution


class LastFitHeuristic(Heuristic):
    """Assigns the last available value to each variable."""
    
    def solve(self, constraints):
        solution = {}
        for var, val in reversed(constraints):
            if var not in solution or solution[var] != val:
                solution[var] = val
        return dict(reversed(solution.items()))


class RandomHeuristic(Heuristic):
    """Assigns a random value to each variable."""
    
    def solve(self, constraints):
        import random
        solution = {}
        for var, _ in constraints:
            solution[var] = random.choice([v for _, v in constraints])
        return solution
