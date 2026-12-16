from collections import defaultdict
from pathlib import Path

from load_data import load_rows

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "source.csv"
RESULTS_PATH = Path(__file__).resolve().parent.parent / "results" / "answers.txt"
CHARTS_DIR = Path(__file__).resolve().parent.parent / "charts"


def count_rows(rows: list[dict[str, str]]) -> int:
    return len(rows)


def sum_column(rows: list[dict[str, str]], column: str) -> float:
    return sum(float(row[column]) for row in rows)


def mean_column(rows: list[dict[str, str]], column: str) -> float:
    return sum_column(rows, column) / len(rows) if rows else 0.0


def group_sum(rows: list[dict[str, str]], key_col: str, val_col: str) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for row in rows:
        totals[row[key_col]] += float(row[val_col])
    return dict(totals)


def top_category(totals: dict[str, float]) -> tuple[str, float]:
    return max(totals.items(), key=lambda item: item[1])
