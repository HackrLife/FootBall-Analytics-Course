# Chapter 9: Scatter Plots

Builds scatter plots from the 2018 World Cup: a basic scatter of chance quality against chance creation, quadrant lines at the group averages, a glow halo for highlighted players and what `zorder` does, a diagonal for expected against actual goals, hand-placed label offsets, and a reusable `build_scatter()` function. The attacker group is the 55 attacking midfielders, wingers and forwards with at least 270 minutes.

1. Open `Scatter Plots Notebook.ipynb` in Colab (or Jupyter) and run the cells in order. The first cells download `statsbomb_per90.py` and `football_style.py` from this repository.
2. The notebook downloads the 2018 World Cup (about 190 MB, around 15 seconds) into a `data` folder. That folder is yours to keep out of git.
3. Charts land in `outputs/` as PNG files.

What you need: Python 3.10 or later with pandas, numpy and matplotlib. Colab has all of them.

Credit line: charts from StatsBomb data carry "Data: StatsBomb" and, once you add it, the StatsBomb logo (`credit(fig, logo_path=...)`).

Data terms: StatsBomb open data may be analysed and shared with credit. It must not be redistributed, so the data is downloaded from StatsBomb and never stored in this repository.
