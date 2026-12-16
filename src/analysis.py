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

def compare_two_groups(rows: list[dict[str, str]], group_col: str, val_col: str, first: str, second: str) -> tuple[float, float]:
    totals = group_sum(rows, group_col, val_col)
    return totals.get(first, 0.0), totals.get(second, 0.0)


def mean_calories_per_minute(rows: list[dict[str, str]]) -> float:
    rates = [float(row["calories"]) / float(row["duration_min"]) for row in rows if float(row["duration_min"]) > 0]
    return sum(rates) / len(rates) if rates else 0.0
