# Chapter 2: How to Model Data

Turns raw StatsBomb match events into one clean row per player: minutes played, 35 counted actions, and every one of them per 90 minutes.

1. Open `How to Model Data Notebook.ipynb` in Google Colab or Jupyter.
2. Run the cells in order. The first run downloads La Liga 2015/16 (380 matches, about 1.3 GB) from StatsBomb's open data repository into a local `data/` folder. It is cached after that.
3. The notebook saves `data/processed/player_season.csv`. Chapter 3 and every later chapter read this file, so run Chapter 2 first and keep the same working folder.

`statsbomb_per90.py` holds the same functions as the notebook, so you can import them in your own projects.

Data: StatsBomb open data (https://github.com/statsbomb/open-data). Credit StatsBomb and show their logo on anything you publish. The data is not included in this repository and must not be redistributed.
