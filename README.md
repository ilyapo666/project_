<<<<<<< HEAD
Анализ данных фитнес-трекера
Автор: Студент Датасет: data/source.csv (180 ежедневных записей физической активности за январь — июнь 2026 года).
=======
# Анализ данных фитнес-трекера

> **Автор:** Попов Илья Дмитриевич ММ-7 
> **Датасет:** `data/source.csv` (`180` ежедневных записей за январь — июнь 2026 года, `8` столбцов)

---

## Исследовательский вопрос
>>>>>>> 6c92f6b (Update README.md)

Исследовательский вопрос
Какие виды активности и месяцы приносят наибольший расход калорий, и чем отличаются будние дни от выходных?

Структура проекта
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
Как запустить
Установите зависимости: pip install numpy matplotlib
Запустите анализ из корня проекта:
python src/analysis.py
Результаты появятся в results/answers.txt, а графики — в папке charts/.
Дашборд
Публичная ссылка на дашборд Yandex DataLens находится в файле dashboard/LINK.txt, скриншот — в dashboard/dashboard.png.
