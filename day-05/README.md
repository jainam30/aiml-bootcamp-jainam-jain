# Functional Python Utilities

## Overview

This module contains reusable Python utility functions based on functional programming concepts.

It includes functions for:

- Finding squares of odd numbers.
- Cleaning names by removing extra whitespace and converting them to uppercase.
- Multiplying corresponding elements from two lists.
- Filtering words containing more than four characters.
- Flattening nested lists into a single list.

## Project Structure

```text
day-05/
├── functional_utils.py
├── test_functional_utils.py
└── README.md
```

## Requirements

- Python 3.10 or higher
- pytest
- black
- ruff
- mypy
- pre-commit

## Setup

Activate your virtual environment and install the required tools:

```bash
python -m pip install pytest black ruff mypy pre-commit
```

## Run Tests

```bash
python -m pytest -v test_functional_utils.py
```

## Code Quality Checks

Run the following commands:

```bash
python -m black --check functional_utils.py test_functional_utils.py
python -m ruff check functional_utils.py test_functional_utils.py
python -m mypy functional_utils.py test_functional_utils.py
```

## Pre-commit Hooks

Install the Git hooks from the repository root:

```bash
pre-commit install
```

Run all configured hooks:

```bash
pre-commit run --all-files
```