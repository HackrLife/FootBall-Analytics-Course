# Football Analytics with Python
### A free course: from zero to publication-ready analysis, on open data

**By Dev Das · HackrLife**

Learn to turn raw football event data into the charts analysts publish: tables, line charts, bar charts, radars, pizza charts, scatter plots and heat maps, then percentile rankings, expected goals, clustering and a full player comparison, match review and scout report.

Everything here is free and runs in Google Colab. The data is open, every chart carries its data credit, and every chapter produces code you can reuse.

---

## Who this course is for

Anyone who likes football and is curious about data. If you have never written a line of code, start at Chapter 1. If you already know some Python, start at Chapter 3 and read Chapter 1 for the way of thinking. If you can build charts and want to learn how analysts frame an argument, read Chapter 1 and go to Chapter 11.

By Chapter 20 you will be able to:

- load event data, turn it into a clean per-90 player table, and check that it is right
- choose the right chart for a question, and build it in a consistent style
- argue a point with data instead of describing what happened
- publish your work on GitHub with the data properly credited

No statistics degree is needed. You need Python, pandas, matplotlib and a willingness to think carefully about football.

---

## What every chapter covers

Each chapter follows the same pattern, so that you can find what you need.

| Part of the chapter | What it gives you |
|---|---|
| **The question** | The football question the chart exists to answer |
| **Data prep** | Which StatsBomb events and columns to use, how to filter them and how to turn them into per-90 numbers |
| **The build** | The chart built in steps, ending as a function you can reuse |
| **Colours and fonts** | How the course style is applied to this chart, and why |
| **When to use it** | Which chart suits which situation, and the common mistakes |
| **Your turn** | Exercises that change one thing at a time, including a different competition |

---

## The chapters

Status: **Ready** chapters are rebuilt on open data. **Being rebuilt** chapters still contain the earlier version of the notebook and are being rewritten on open data, one at a time.

### Part I: Foundations

| # | Chapter | What you learn | What you build | Status |
|---|---------|----------------|----------------|--------|
| 01 | [The Analytical Question](Chapter%201/) | Asking an arguable question, per-90 rates, chart choice | A bar chart and a finishers-vs-creators scatter from the 2018 World Cup | Ready |
| 02 | [How to Model Data](Chapter%202/) | Event data to a clean player table, with checks | A per-90 table for La Liga 2015/16 | Ready |
| 03 | [Colours and Themes](Chapter%203/) | A reusable visual style and credit line | The `football_style` module | Ready |
| 04 | [Data Tables](Chapter%204/) | Styling tables with pandas | A publication-ready stats table | Being rebuilt |

### Part II: Core charts

| # | Chapter | What you learn | What you build | Status |
|---|---------|----------------|----------------|--------|
| 05 | [Career Arc](Chapter%205/) | Line charts and smoothing | A career arc comparing two players | Being rebuilt |
| 06 | [Comparison Bar Charts](Chapter%206/) | Grouped bars | A head-to-head metrics bar chart | Being rebuilt |
| 07 | [Radar Charts](Chapter%207/) | Polar coordinates | A dual player radar on any six metrics | Being rebuilt |
| 08 | [Pizza Charts](Chapter%208/) | Wedge geometry and percentiles | A pizza profile on any ten metrics | Being rebuilt |
| 09 | [Scatter Plots](Chapter%209/) | Peer groups and quadrants | A quadrant scatter with a peer group | Being rebuilt |
| 10 | [Heat Maps](Chapter%2010/) | Two-dimensional colour grids | A pitch heat map from event locations | Being rebuilt |

### Part III: Advanced analysis

| # | Chapter | What you learn | What you build | Status |
|---|---------|----------------|----------------|--------|
| 11 | Percentile Ranking | Normalisation against a peer group | A percentile benchmark system | Planned |
| 12 | Correlation and Regression | Statistical relationships | A regression analysis on football data | Planned |
| 13 | xG and Expected Metrics | Expected value | An xG over- and under-performance chart | Planned |
| 14 | Career Trajectory Modelling | Trend analysis | A career peak and decline model | Planned |
| 15 | Clustering Players | Machine learning basics | A player-type cluster analysis | Planned |

### Part IV: The full project

| # | Chapter | What you learn | What you build | Status |
|---|---------|----------------|----------------|--------|
| 16 | Building a Player Comparison | A full analysis from question to verdict | Eight charts and one argument | Planned |
| 17 | Building a Match Review | Match-level event data | A complete match review chart suite | Planned |
| 18 | Building a Scout Report | Positional analysis | A one-page scout report | Planned |
| 19 | Publishing Your Work | Distribution and crediting | A GitHub repository and a write-up | Planned |
| 20 | Building Your Portfolio | Showing your work | A professional analytics portfolio | Planned |

---

## How to use the course

**Google Colab (easiest).** Open a chapter's notebook from GitHub with Colab's "Open in Colab" option and run the cells in order. Nothing to install.

**Locally.**

```bash
git clone https://github.com/HackrLife/FootBall-Analytics-Course.git
cd FootBall-Analytics-Course
pip install pandas numpy matplotlib jupyter
jupyter notebook
```

Run every chapter from the same working folder. Chapter 2 saves the player table to a `data/` folder and later chapters read from it.

---

## The data

The course runs on free, openly available data.

- **StatsBomb open data** (https://github.com/statsbomb/open-data): event-level data for many competitions. Chapters 1 to 3 use the 2018 World Cup and La Liga 2015/16.
- **Wyscout public match event dataset** (Pappalardo et al., 2019, Scientific Data 6:236, CC BY 4.0): used in later chapters to show the same code working on a second provider.

StatsBomb's Public Data User Agreement asks you to credit StatsBomb and show the StatsBomb logo on anything you publish from the data, not to redistribute the data, and not to sell it or analysis derived from it. You can also register your interest at https://statsbomb.com/resource-centre. This repository therefore holds code only. Chapter 2 downloads the data straight from StatsBomb into a `data/` folder that git ignores, and the logo comes from the StatsBomb Media Pack.

If you use the Wyscout dataset, please cite both papers listed on its figshare page: https://figshare.com/collections/Soccer_match_event_dataset/4415000

### Where to find more data

| Source | What it contains | Best for |
|--------|------------------|----------|
| [StatsBomb Open Data](https://github.com/statsbomb/open-data) | Event data for selected competitions | Match analysis, xG, per-90 tables |
| [Wyscout public dataset](https://figshare.com/collections/Soccer_match_event_dataset/4415000) | Events for five leagues (2017/18), the 2018 World Cup and Euro 2016 | A second provider to compare against |
| [football-data.co.uk](https://football-data.co.uk) | Historical match results and odds | Regression, prediction |

Check the terms of any source before you publish work built on it.

---

## The reusability principle

Every chart follows the same three steps.

```python
# 1. DATA: filter the player table
pool = season[(season["minutes"] >= 270) & season["position_group"].isin(["AM", "W", "FW"])]

# 2. STYLE: one line, defined in Chapter 3
apply_theme()

# 3. CHART: change the metrics, keep the structure
fig, ax = new_figure("Title that states the point", "Scope of the data")
ax.scatter(pool["npxg_p90"], pool["xa_p90"], **style_marks(SKY))
credit(fig, STATSBOMB_CREDIT, "Competition and season")
```

Change the data and the labels, and the rest stays the same.

---

## The design system

Every chart shares one pastel-on-white style, built in Chapter 3: six soft colours, each with a darker edge, dark slate text, a fixed meaning for each colour, and a data credit on every chart.

```python
from football_style import *      # Chapter 3 module
apply_theme()
fig, ax = new_figure("Title", "Subtitle")
```

---

## Roadmap

- Video walkthroughs for each chapter
- Audio episodes on the question behind each chart
- Further exercises with fresh competitions
- The rest of the chapters above, rebuilt or written on open data

---

## Requirements

```
matplotlib >= 3.8
pandas     >= 2.0
numpy      >= 1.26
jupyter    >= 1.0
```

---

## About this work

Built by Dev Das as a personal project, on my own time and equipment. It is not connected to or endorsed by any employer.

## Licence

Code: **MIT**. Use it, adapt it, build on it freely.
Written content: © 2026 HackrLife Media LLC.

**[Start with Chapter 1 →](Chapter%201/)**
