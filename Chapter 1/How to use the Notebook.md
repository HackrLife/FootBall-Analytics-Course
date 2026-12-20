# Chapter 1: The Analytical Question

Teaches that the question comes before the chart, and builds the first two charts of the course from the 2018 World Cup.

**Open** `Crafting The Analytical Question Notebook.ipynb` in Google Colab (or Jupyter) and run the cells in order. The first data cell downloads about 190 MB from StatsBomb's open data repository and takes around 15 seconds.

**You will**

1. see the difference between a descriptive and an argumentative analysis, using Harry Kane's 6 goals and his 1.7 non-penalty expected goals
2. load real event data and check it against the official goal count
3. build a bar chart in three steps: plain, styled, then labelled and credited
4. build a finishers-vs-creators scatter plot, and learn why the question chose the chart

**Files the notebook fetches by itself:** `statsbomb_per90.py` from Chapter 2 and `football_style.py` from Chapter 3. Both are built from scratch in those chapters.

**Common mistakes**

- Charting before writing the question. If you cannot state what result would change your mind, the chart has no job yet.
- Comparing totals between players with different minutes. Use per 90, and set a minimum number of minutes before you look at the results.
- Reading a three-match sample as a verdict on a player.

Data: StatsBomb open data. Credit StatsBomb, and add their logo, on anything you publish from it. The data is not stored in this repository and must not be redistributed.
