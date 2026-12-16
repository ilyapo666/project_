# Анализ данных фитнес-трекера

> **Автор:** Попов Илья Дмитриевич ММ-7  
> **Датасет:** `data/source.csv` (`180` ежедневных записей за январь — июнь 2026 года, `8` столбцов)

---

## Исследовательский вопрос

Какие виды активности и месяцы приносят наибольший расход калорий, и чем отличаются будние дни от выходных?

---

## Структура проекта

```text
project/
├── README.md
├── report.md
├── data/
│   └── source.csv
├── src/
│   ├── load_data.py
│   └── analysis.py
├── results/
│   └── answers.txt
├── charts/
│   ├── by_month.png
│   ├── by_category.png
│   ├── histogram.png
│   └── scatter.png
└── dashboard/
    ├── LINK.txt
    └── dashboard.png
