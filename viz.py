import argparse
import sys
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


def is_numeric_dtype(series: pd.Series) -> bool:
	return pd.api.types.is_numeric_dtype(series)


def visualize(csv_path: Path, column: str, bins: int = 10, title: str | None = None, output: Path | None = None) -> None:
	if not csv_path.exists():
		raise FileNotFoundError(f"CSV not found: {csv_path}")

	df = pd.read_csv(csv_path)
	if column not in df.columns:
		raise ValueError(f"Column '{column}' not in CSV. Available: {list(df.columns)}")

	series = df[column].dropna()
	plt.figure(figsize=(8, 5))

	if is_numeric_dtype(series):
		plt.hist(series, bins=bins, edgecolor="black")
		plt.xlabel(column)
		plt.ylabel("Count")
		plt.title(title or f"Distribution of {column}")
	else:
		counts = series.astype(str).value_counts().sort_index()
		counts.plot(kind="bar", color="#4C78A8", edgecolor="black")
		plt.xlabel(column)
		plt.ylabel("Count")
		plt.title(title or f"Distribution of {column}")
		plt.xticks(rotation=45, ha="right")
		plt.tight_layout()

	plt.grid(axis="y", linestyle=":", alpha=0.5)

	if output:
		plt.savefig(output, bbox_inches="tight", dpi=150)
	else:
		plt.show()



def main(argv: list[str]) -> int:
	parser = argparse.ArgumentParser(description="Visualize distribution of a CSV column as histogram/bar chart.")
	parser.add_argument("csv", type=Path, help="Path to CSV file")
	parser.add_argument("column", type=str, help="Column name to visualize")
	parser.add_argument("--bins", type=int, default=10, help="Number of bins for numeric histograms")
	parser.add_argument("--title", type=str, default=None, help="Optional chart title")
	parser.add_argument("--output", type=Path, default=None, help="Optional path to save the figure instead of showing")
	args = parser.parse_args(argv)

	visualize(args.csv, args.column, bins=args.bins, title=args.title, output=args.output)
	return 0


if __name__ == "__main__":
	sys.exit(main(sys.argv[1:]))
