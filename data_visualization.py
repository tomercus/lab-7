"""
Laboratory Work 7
Тема: Візуалізація даних за допомогою бібліотек Python.
Показник Світового банку: SP.POP.TOTL — Population, total.
Країни: Україна та Польща.
"""

import csv
from pathlib import Path
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "data" / "world_bank_population_ukraine_poland.csv"
CHART_DIR = BASE_DIR / "charts"
COUNTRIES = ("Ukraine", "Poland")


def load_data():
    """Зчитує підготовлені дані Світового банку з CSV-файлу."""
    rows = []
    with CSV_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            rows.append({
                "year": int(row["year"]),
                "country": row["country"],
                "population": int(row["population"])
            })
    return rows


def get_series(rows, country):
    """Повертає роки та значення показника для вибраної країни."""
    selected = [r for r in rows if r["country"].casefold() == country.casefold()]
    selected.sort(key=lambda item: item["year"])
    return ([r["year"] for r in selected],
            [r["population"] for r in selected])


def plot_dynamics(rows):
    """Будує лінійний графік динаміки населення двох країн."""
    plt.figure(figsize=(10, 6))
    for country in COUNTRIES:
        years, values = get_series(rows, country)
        plt.plot(years, values, marker="o", linewidth=2, label=country)
    plt.title("Динаміка чисельності населення: Україна та Польща")
    plt.xlabel("Рік")
    plt.ylabel("Чисельність населення, осіб")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend(title="Країна")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "population_dynamics.png", dpi=150)
    plt.close()


def plot_bar_chart(rows, country):
    """Будує стовпчикову діаграму для країни, введеної користувачем."""
    if country.casefold() not in [name.casefold() for name in COUNTRIES]:
        raise ValueError("Для цієї роботи доступні країни: Ukraine або Poland.")
    years, values = get_series(rows, country)
    plt.figure(figsize=(10, 6))
    plt.bar([str(y) for y in years], values)
    plt.title(f"Чисельність населення: {country}")
    plt.xlabel("Рік")
    plt.ylabel("Чисельність населення, осіб")
    plt.xticks(rotation=45)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "population_bar.png", dpi=150)
    plt.close()


def plot_pie_chart(rows, year):
    """Порівнює частки України та Польщі за рік, введений користувачем."""
    values = {}
    for country in COUNTRIES:
        match = [r["population"] for r in rows
                 if r["country"] == country and r["year"] == year]
        if not match:
            raise ValueError(f"Для {country} немає даних за {year} рік.")
        values[country] = match[0]

    plt.figure(figsize=(7, 7))
    plt.pie(
        list(values.values()),
        labels=list(values.keys()),
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title(f"Порівняння чисельності населення України та Польщі, {year} рік")
    plt.axis("equal")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "population_pie.png", dpi=150)
    plt.close()


def main():
    CHART_DIR.mkdir(exist_ok=True)
    rows = load_data()

    print("ВІЗУАЛІЗАЦІЯ ДАНИХ СВІТОВОГО БАНКУ")
    print("Показник: SP.POP.TOTL — загальна чисельність населення")
    print("Країни: Ukraine та Poland")
    print(f"Кількість записів: {len(rows)}")

    plot_dynamics(rows)
    print("1. Лінійний графік збережено: charts/population_dynamics.png")

    country = input("Введіть назву країни для стовпчикової діаграми (Ukraine/Poland): ").strip()
    plot_bar_chart(rows, country)
    print("2. Стовпчикову діаграму збережено: charts/population_bar.png")

    year = int(input("Введіть рік для кругової діаграми (1990, 2000, 2016–2025): ").strip())
    plot_pie_chart(rows, year)
    print("3. Кругову діаграму збережено: charts/population_pie.png")
    print("Усі графіки успішно побудовано.")


if __name__ == "__main__":
    main()
