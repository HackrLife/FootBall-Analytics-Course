# Chapter 6: Bar Charts for Comparison

Builds three bar charts from the 2018 World Cup: a ranked horizontal bar chart with an average line and value labels, tier-coloured bars for all 32 teams, and grouped bars that split each player into npxG/90 and xA/90. It ends with a reusable `build_bar_chart()` function.

1. Open `Comparison Bar Charts Notebook.ipynb` in Colab (or Jupyter) and run the cells in order. The first cells download `statsbomb_per90.py` and `football_style.py` from this repository.
2. The notebook downloads the 2018 World Cup (about 190 MB, around 15 seconds) into a `data` folder. That folder is yours to keep out of git.
3. Charts land in `outputs/` as PNG files.

What you need: Python 3.10 or later with pandas, numpy and matplotlib. Colab has all of them.

Credit line: charts from StatsBomb data carry "Data: StatsBomb" and, once you add it, the StatsBomb logo (`credit(fig, logo_path=...)`).

Data terms: StatsBomb open data may be analysed and shared with credit. It must not be redistributed, so the data is downloaded from StatsBomb and never stored in this repository.
