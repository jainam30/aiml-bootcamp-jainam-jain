# AI/ML Bootcamp

Python exercises and Jupyter notebooks organized by study day. Topics include
Python fundamentals, object-oriented programming, iterators, functional
programming, engineering practices, NumPy, and data visualization.

## Setup

Use Python 3.12 or newer. From the repository root, create and activate a
virtual environment, then install the project dependencies.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

In VS Code or Jupyter, select the `.venv` environment as the notebook kernel.

## Tests

Run the Python tests from the repository root:

```bash
python -m pytest -v
```

## Project layout

- `day-*/` contains study-day notebooks, exercises, and supporting data or
  images.
- `day-05/` includes reusable Python functions, tests, and notes on engineering
  tools.
- `requirements.txt` lists the Python packages used by the notebooks and
  development checks.
