# Chapter 4: Data Tables

Builds a publication-ready team table for the 2018 World Cup, styles it with pandas, draws the same table as a PNG, and ends with a reusable `build_stats_table()` function.

1. Open `How To Create Tables Notebook.ipynb` in Colab (or Jupyter) and run the cells in order. The first cells download `statsbomb_per90.py` and `football_style.py` from this repository.
2. The notebook downloads the 2018 World Cup (about 190 MB, around 15 seconds) into a `data` folder. That folder is yours to keep out of git.
3. Outputs land in `outputs/`: `ch4_team_table.html` (paste into Ghost, beehiiv or Substack) and `ch4_team_table.png` (for X and LinkedIn).

What you need: Python 3.10 or later with pandas, numpy, matplotlib and jinja2. Colab has all of them.

Credit line: charts and tables from StatsBomb data carry "Data: StatsBomb" and, once you add it, the StatsBomb logo (`credit(fig, logo_path=...)`). Add the credit to HTML tables yourself, in the caption or in the text under the table.

Data terms: StatsBomb open data may be analysed and shared with credit. It must not be redistributed, so the data is downloaded from StatsBomb and never stored in this repository.
