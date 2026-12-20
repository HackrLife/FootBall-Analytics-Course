# Chapter 10: Heat Maps

Builds heat maps from the 2018 World Cup: a players-by-matches grid drawn from `Rectangle` patches with a colour map and `Normalize`, text colour chosen from cell luminance, a diverging grid centred on each player's own average, a reusable `build_heatmap()` function, and a pitch heat map of where two midfielders received the ball, raw and smoothed. The grid covers Croatia's outfield players across their seven matches.

1. Open `Heat Maps Notebook.ipynb` in Colab (or Jupyter) and run the cells in order. The first cells download `statsbomb_per90.py` and `football_style.py` from this repository.
2. The notebook downloads the 2018 World Cup (about 190 MB, around 15 seconds) into a `data` folder. That folder is yours to keep out of git.
3. Charts land in `outputs/` as PNG files.

What you need: Python 3.10 or later with pandas, numpy and matplotlib. Colab has all of them.

Credit line: charts from StatsBomb data carry "Data: StatsBomb" and, once you add it, the StatsBomb logo (`credit(fig, logo_path=...)`).

Data terms: StatsBomb open data may be analysed and shared with credit. It must not be redistributed, so the data is downloaded from StatsBomb and never stored in this repository.
