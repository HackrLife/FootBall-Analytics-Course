# Chapter 5: Line Charts and Career Arcs

Builds a season-by-season career line for Lionel Messi from 16 La Liga seasons, compares three ways of smoothing it, puts two metrics on one chart, draws the cumulative xG race for the 2018 World Cup final, and ends with a reusable `build_career_arc()` function.

1. Open `Line Chart Career Arc Notebook.ipynb` in Colab (or Jupyter) and run the cells in order. The first cells download `statsbomb_per90.py` and `football_style.py` from this repository.
2. The career table needs 17 La Liga seasons from StatsBomb: about 2 GB and 5 to 10 minutes, once. The result is cached in `data/processed/`, so reruns are instant. To download less, delete entries from `SEASONS` in the notebook (the last eight seasons come to roughly 1 GB).
3. The match chart reads one event file from the 2018 World Cup, which the notebook downloads as well.
4. Outputs land in `outputs/` as PNG files.

What you need: Python 3.10 or later with pandas, numpy, matplotlib and scipy. Colab has all of them.

Credit line: charts from StatsBomb data carry "Data: StatsBomb" and, once you add it, the StatsBomb logo (`credit(fig, logo_path=...)`).

Data terms: StatsBomb open data may be analysed and shared with credit. It must not be redistributed, so the data is downloaded from StatsBomb and never stored in this repository.
