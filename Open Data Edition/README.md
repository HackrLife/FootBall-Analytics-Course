# Football Analytics with Python: Open Data Edition

The same course, rebuilt on free, openly available data so that anyone can follow along and publish their own work. Everything here is free and fully credited.

Learn to build the charts football analysts use (tables, line charts, bar charts, radars, pizza charts, scatter plots, heat maps) and then use them for match reviews, player profiles and player comparisons.

## Chapters

| Chapter | What you build | Status |
|---|---|---|
| [2. How to model data](Chapter%202%20How%20to%20Model%20Data/) | A per-90 player table for all of La Liga 2015/16, built from raw StatsBomb events and checked against every real scoreline | Ready |
| [3. Colours and themes](Chapter%203%20Colours%20and%20Themes/) | The pastel-on-white house style: palette, theme, credit line, and your first styled scatter, bar chart and heat map | Ready |

The remaining chapters are being rebuilt on the same data. The original chapters in the folders next to this one keep working as before.

## Data and credit

The course uses the **StatsBomb open data** (https://github.com/statsbomb/open-data) and, in later chapters, the **Wyscout public match event dataset** (Pappalardo et al., 2019, Scientific Data 6:236, CC BY 4.0).

StatsBomb's Public Data User Agreement asks you to:

- credit StatsBomb and show the StatsBomb logo on anything you publish from the data (the logo is in the StatsBomb Media Pack),
- not redistribute or sell the data, and not commercially exploit it or analysis derived from it,
- register your interest at https://statsbomb.com/resource-centre.

For that reason this folder holds code only. Each notebook downloads the data straight from StatsBomb into a local `data/` folder, which git ignores.

If you use the Wyscout dataset, please cite both papers listed on its figshare page: https://figshare.com/collections/Soccer_match_event_dataset/4415000

## Running a chapter

Open the notebook in Google Colab or Jupyter and run the cells in order. Run every chapter from the same working folder, because Chapter 3 reads the table that Chapter 2 saves. The first download of a full season is about 1.3 GB and is cached after that.

Requirements: Python 3.10 or later, `pandas`, `numpy`, `matplotlib`.
