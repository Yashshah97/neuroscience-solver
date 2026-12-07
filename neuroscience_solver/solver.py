"""
Neural signal constraint solver.

This module implements the core solver class and its pluggable strategies.
"""

from dataclasses import dataclass
from typing import List, Dict

@dataclass
class Constraint:
    """Represents a single constraint."""
    id: str
    value: float

class Solver:
    """
    The core constraint solver.

    This class is responsible for solving constraints using various strategies.
    """

    def __init__(self):
        self.strategies = {}

    def add_strategy(self, name: str, strategy: 'Strategy') -> None:
        """Register a new strategy."""
        self.strategies[name] = strategy

    def solve(self, constraints: List[Constraint]) -> Dict[str, float]:
        """
        Solve the given constraints using registered strategies.

        :param constraints: A list of constraints to solve.
        :return: A dictionary mapping constraint IDs to their solution values.
        """
        solutions = {}
        for constraint in constraints:
            strategy = self.strategies.get(constraint.id)
            if strategy is not None:
                solutions[constraint.id] = strategy.solve(constraint.value)
        return solutions

@dataclass
class Strategy:
    """Represents a pluggable strategy."""
    def solve(self, value: float) -> float:
        """Solve the given constraint using this strategy."""
        raise NotImplementedError("Subclasses must implement solve")
