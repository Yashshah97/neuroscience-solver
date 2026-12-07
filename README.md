# Neuroscience Constraint Solver

This project provides a flexible and extensible constraint solver for neural signal and spike-train data, allowing researchers to efficiently tackle complex problems in neuroscience through the use of heuristics and customizable strategies. Built from scratch in pure Python, this tool includes comprehensive testing and documentation to ensure reliability and ease of use. With its modular design, users can easily adapt and extend the solver to suit their specific needs.

## What makes it unique

Combines neural signal and spike-train data with a heuristic solver with pluggable strategies and benchmarks — a niche where few ready-made tools exist.

## Features

- **`neuroscience_solver/solver.py`** — The core solver class and its strategies
- **`neuroscience_solver/heuristics.py`** — Pluggable heuristics for the solver
- **`neuroscience_solver/benchmarks.py`** — Benchmarks for measuring solver performance
- **`neuroscience_solver/datasets.py`** — Functions for loading and manipulating neural signal datasets
- **`neuroscience_solver/utils.py`** — Miscellaneous utility functions used throughout the project
- **`neuroscience_solver/tests.py`** — Unit tests for the solver and its components

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/neuroscience-solver.git
cd neuroscience-solver

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
neuroscience-solver/
├── neuroscience_solver/
│   ├── solver.py
│   ├── heuristics.py
│   ├── benchmarks.py
│   ├── datasets.py
│   ├── utils.py
│   ├── tests.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **neuroscience** · Archetype: **solver** ·
Built autonomously by JARVIS on 2026-12-07. MIT licensed.
