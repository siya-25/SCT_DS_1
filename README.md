# Population Distribution Visualization

This small utility plots a histogram (for numeric columns) or a bar chart (for categorical columns) from a CSV file.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows PowerShell
pip install -r requirements.txt
```

## Example Data

A sample dataset is included at `data/population.csv` with columns: `id`, `age`, `gender`.

## Usage

Show histogram of age:

```bash
python viz.py data/population.csv age --bins 12
```

Show bar chart of gender distribution:

```bash
python viz.py data/population.csv gender
```

Save the figure instead of showing it:

```bash
python viz.py data/population.csv age --output age_hist.png
```
