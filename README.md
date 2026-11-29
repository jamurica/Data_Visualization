# Data Visualization in Python: From Static Charts to Interactive Dashboards

*NBA 2K20 roster data, bicycle retail sales, and Olympic athlete-event records*

![Python](https://img.shields.io/badge/Python-3.13-3776AB)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.10-11557C)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13-4C72B0)
![Bokeh](https://img.shields.io/badge/Bokeh-3.7-E86C41)
![Streamlit](https://img.shields.io/badge/Streamlit-1.50-FF4B4B)
![Plotly](https://img.shields.io/badge/Plotly-6.3-3F4F75)

## Overview

This portfolio brings together four graduate Data Science labs on exploratory visualization, statistical graphics, and interactive dashboards. The 36 sections and applications progress from Matplotlib charts through Seaborn comparisons and Bokeh interactions to standalone Streamlit applications. NBA ratings are in-game attributes from the NBA 2K20 roster.

## Selected Visualizations

<table>
  <tr>
    <td width="50%"><strong>Matplotlib · Team payroll by draft round</strong><br><img src="assets/previews/matplotlib-payroll.png" alt="Stacked team payroll bars split by draft category"></td>
    <td width="50%"><strong>Seaborn · Retail revenue error bars</strong><br><img src="assets/previews/seaborn-error-bars.png" alt="Four panels comparing standard error, standard deviation, confidence and percentile intervals"></td>
  </tr>
  <tr>
    <td width="50%"><strong>Bokeh · Olympic medalist records</strong><br><img src="assets/previews/bokeh-olympic.png" alt="Interactive Olympic dashboard with NOC, year and season controls"></td>
    <td width="50%"><strong>Streamlit · Salary, rating and team</strong><br><img src="assets/previews/streamlit-dashboard.png" alt="Advanced NBA 2K20 dashboard with filters and a team-colored salary and rating scatter plot"></td>
  </tr>
</table>

## Visualization Modules

| Module | Scope | Techniques |
| --- | --- | --- |
| [Matplotlib](notebooks/01_matplotlib.ipynb) | 16 NBA 2K20 sections | Histograms, hexbin, grouped and stacked bars, pie charts, lines, variability bands, bubble chart, animation, heatmap, and radar chart |
| [Seaborn](notebooks/02_seaborn.ipynb) | 13 bicycle retail sections | Faceted trends, KDE and ECDF, joint and pair plots, categorical distributions, and error bars |
| [Bokeh](notebooks/03_bokeh.ipynb) | 4 NBA and Olympic sections | Custom hover and selection tools, linked axes and crosshairs, clickable legends, and a Python-backed medalist dashboard |
| [Streamlit](notebooks/04_streamlit.ipynb) | 3 NBA 2K20 applications | CSV upload, data exploration, filters, KPIs, and configurable Plotly graphics |

## Datasets

| Dataset | Contents and use |
| --- | --- |
| [dane_nba2k20.csv](data/dane_nba2k20.csv) | Player game ratings, team, listed salary, measurements and draft details. The NBA modules filter to NBA 2K20 rows with a team. [Kaggle source](https://www.kaggle.com/datasets/isaienkov/nba2k20-player-dataset) |
| [dane_rowery.csv](data/dane_rowery.csv) | Retail sales records for bicycles, clothing and accessories, with customer demographics, quantities and financial fields. |
| [athlete_events_pd.csv](data/athlete_events_pd.csv) | Olympic athlete-event records. The dashboard counts medal-winning rows by NOC, year and medal type. A team medal can contribute multiple rows. |

See [dataset notes](data/README.md) for record counts and usage.

## Project Structure

```text
data/               Original CSV files and dataset notes
notebooks/          Four numbered notebooks
apps/               Three Streamlit apps and one Bokeh server app
assets/previews/    Rendered charts and dashboard screenshots
AGENTS.md           Project instructions
requirements.txt    Tested package versions
```

## Installation

Tested on Windows with Python 3.13.4. From the repository root, create and activate a local environment.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

## Running the Notebooks

```shell
jupyter notebook
```

Open the notebooks in order or run a module independently. The Matplotlib and Seaborn notebooks include rendered outputs. Run the Matplotlib animation and Bokeh figures in Jupyter for playback and interaction. The final Bokeh cell starts a local server from Jupyter. Open Jupyter through `http://localhost:8888` for the default embedded server configuration. The Streamlit notebook documents the three implementations, which run as individual apps.

## Running the Streamlit Applications

Run any one command from the repository root and upload [dane_nba2k20.csv](data/dane_nba2k20.csv) in the app.

```shell
streamlit run apps/01_data_explorer.py
streamlit run apps/02_interactive_dashboard.py
streamlit run apps/03_advanced_dashboard.py
```

## Running the Bokeh Application

```shell
bokeh serve apps/olympic_medal_dashboard.py --show
```

Select a National Olympic Committee code, a year range, and a season. The year filter updates when you release the slider.

## Key Skills Demonstrated

- Exploratory analysis, data cleaning, reshaping, and grouped aggregation
- Statistical and multivariate visualization, including density estimates and interval comparisons
- Interactive analytics with linked plots, filters, tooltips, and Python callbacks
- Dashboard development and data storytelling through progressively richer views
