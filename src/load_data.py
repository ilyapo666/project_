import csv


def load_rows(csv_path: str) -> list[dict[str, str]]:
    with open(csv_path, "r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))
