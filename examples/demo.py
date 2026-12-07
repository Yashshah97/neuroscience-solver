"""Demo for Neuroscience Constraint Solver."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import neuroscience_solver

print("Neuroscience Constraint Solver", "v" + neuroscience_solver.__version__)
print("modules:", [m for m in dir(neuroscience_solver) if not m.startswith('_')])
