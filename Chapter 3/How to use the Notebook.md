# Chapter 3: Colours and Themes

Defines the course's visual style: a pastel-on-white palette, a matplotlib theme, a credit line that goes on every chart, and your first styled scatter, bar chart and heat map.

1. Run Chapter 2 first. This notebook reads `data/processed/player_season.csv` from the same working folder.
2. Open `How to create Colors and Themes Notebook.ipynb` and run the cells in order.
3. `football_style.py` holds the style as an importable module. Every later chapter starts with `from football_style import *`.

Credit line: charts from StatsBomb data carry "Data: StatsBomb" and, once you add it, the StatsBomb logo (`credit(fig, logo_path=...)`). Charts from the Wyscout public dataset use the Wyscout credit line in the module.
