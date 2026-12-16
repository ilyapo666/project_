import csv
from pathlib import Path


def load_rows(csv_path: str | Path) -> list[dict[str, str]]:
    with Path(csv_path).open("r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


