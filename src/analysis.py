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

import numpy as np

def run_numpy_block(rows: list[dict[str, str]]) -> dict[str, object]:
    values = np.array([float(row["calories"]) for row in rows], dtype=float)
    mean_val = float(values.mean())
    max_val = float(values.max())
    above_average = values[values > mean_val]

    table = np.array([[float(row["duration_min"]), float(row["calories"])] for row in rows], dtype=float)

    return {
        "values_shape": values.shape,
        "mean_val": mean_val,
        "max_val": max_val,
        "above_avg_count": len(above_average),
        "table_shape": table.shape,
        "table_slice": table[:3, :2],
    }

import matplotlib.pyplot as plt

def build_charts(rows: list[dict[str, str]], by_month: dict[str, float], by_category: dict[str, float]) -> None:
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    months = list(by_month.keys())
    month_vals = [by_month[m] for m in months]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(months, month_vals, marker="o")
    ax.set_title("Калории по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Калории, ккал")
    fig.savefig(CHARTS_DIR / "by_month.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    categories = list(by_category.keys())
    cat_vals = [by_category[c] for c in categories]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(categories, cat_vals)
    ax.set_ylim(bottom=0)
    ax.set_title("Калории по типам активности")
    ax.set_xlabel("Тип активности")
    ax.set_ylabel("Калории, ккал")
    fig.savefig(CHARTS_DIR / "by_category.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    calories_list = [float(row["calories"]) for row in rows]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(calories_list, bins=15)
    ax.set_title("Распределение сожжённых калорий")
    ax.set_xlabel("Калории, ккал")
    ax.set_ylabel("Количество дней")
    fig.savefig(CHARTS_DIR / "histogram.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    durations = [float(row["duration_min"]) for row in rows]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(durations, calories_list, alpha=0.7)
    ax.set_title("Зависимость калорий от длительности тренировки")
    ax.set_xlabel("Длительность, мин")
    ax.set_ylabel("Калории, ккал")
    fig.savefig(CHARTS_DIR / "scatter.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    rows = load_rows(CSV_PATH)

    total_rows = count_rows(rows)
    total_calories = sum_column(rows, "calories")
    avg_steps = mean_column(rows, "steps")

    by_category = group_sum(rows, "activity_type", "calories")
    best_activity, best_activity_cal = top_category(by_category)

    by_month = group_sum(rows, "month", "calories")
    jan_calories = by_month.get("2026-01", 0.0)

    weekday_cal, weekend_cal = compare_two_groups(rows, "day_type", "calories", "Будни", "Выходной")
    avg_intensity = mean_calories_per_minute(rows)

    np_info = run_numpy_block(rows)

    month_lines = "\n".join(f"  {m}: {val:.0f} ккал" for m, val in by_month.items())
    output = (
        f"Строк в файле: {total_rows}\n"
        f"Всего сожжено калорий: {total_calories:.0f} ккал\n"
        f"Среднее количество шагов в день: {avg_steps:.0f}\n"
        f"Самый энергозатратный тип активности: {best_activity} ({best_activity_cal:.0f} ккал)\n"
        f"Калории в январе (2026-01): {jan_calories:.0f} ккал\n"
        f"Калории по месяцам:\n{month_lines}\n"
        f"Сравнение групп: Будни = {weekday_cal:.0f} ккал, Выходные = {weekend_cal:.0f} ккал\n"
        f"Средняя интенсивность (калории / минута): {avg_intensity:.2f} ккал/мин\n\n"
        f"NumPy values.shape: {np_info['values_shape']}\n"
        f"NumPy mean / max: {np_info['mean_val']:.2f} / {np_info['max_val']:.2f}\n"
        f"Значений выше среднего: {np_info['above_avg_count']}\n"
        f"NumPy table.shape: {np_info['table_shape']}\n"
        f"NumPy table[:3, :2]:\n{np_info['table_slice']}\n"
    )

    print(output)
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(output, encoding="utf-8")

    build_charts(rows, by_month, by_category)


if __name__ == "__main__":
    main()
