# Laboratory Work 7 — Data Visualization Using Python Libraries

**Student:** Tamirlan Gutiev Timurovich  
**Group:** CS-54eng  
**Teacher:** Парфененко Юлія Вікторівна  
**Subject:** Програмування мовою Python

## Обрані дані
- Показник: `SP.POP.TOTL` — Population, total (загальна чисельність населення).
- Країни: Україна (`UKR`) та Польща (`POL`).
- Часовий ряд: 1990, 2000 та 2016–2025 роки.
- Джерело: World Bank, World Development Indicators.

## Файли
- `data_visualization.py` — побудова лінійного, стовпчикового та кругового графіків.
- `data/world_bank_population_ukraine_poland.csv` — дані для двох країн.
- `report.docx` — звіт.
- `charts/` — згенеровані діаграми.

## Запуск
Потрібен Python 3.9+ та бібліотеки matplotlib.

```bash
pip install matplotlib
python data_visualization.py
```

Під час запуску введіть `Ukraine` або `Poland`, а потім один із доступних років: `1990`, `2000`, `2016`–`2025`.

## Джерела
- World Bank DataBank: https://databank.worldbank.org/reports.aspx?country=UKR%2CPOL&series=SP.POP.TOTL&source=2
- World Bank API documentation: https://datahelpdesk.worldbank.org/knowledgebase/articles/898581-api-basic-call-structures
- Indicator page: https://data.worldbank.org/indicator/SP.POP.TOTL

## Примітка щодо набору даних
CSV містить річні значення для 1990, 2000 та кожного року з 2016 до 2025 включно. Це не суцільний часовий ряд за 1991–2015 роки. У разі потреби повний часовий ряд можна завантажити з Indicators API.
