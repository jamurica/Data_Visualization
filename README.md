# Data Visualization in Python

**From exploratory data analysis to interactive dashboards**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=flat-square)
![Bokeh](https://img.shields.io/badge/Bokeh-F2A900?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white)

## Overview

This repository presents a collection of data visualization and exploratory data analysis techniques implemented in Python.

The project explores different approaches to presenting, analyzing and interpreting structured data, ranging from static charts and statistical visualizations to interactive web-based dashboards.

Originally developed as part of graduate-level Data Science coursework, the project combines practical data analysis with visualization design across three domains: basketball, retail sales and Olympic sports.

**4 visualization modules · 36 analytical sections and applications · 3 datasets**

## Selected Visualizations

Select any preview to open the full-size image.

<table>
  <tr>
    <td width="50%"><strong>Matplotlib · Team payroll by draft round</strong><br><a href="assets/previews/matplotlib-payroll.png"><img src="assets/previews/matplotlib-payroll.png" alt="Stacked bars of NBA 2K20 team payroll by draft round"></a></td>
    <td width="50%"><strong>Seaborn · Retail revenue error bars</strong><br><a href="assets/previews/seaborn-error-bars.png"><img src="assets/previews/seaborn-error-bars.png" alt="Four panels comparing error bars for retail revenue"></a></td>
  </tr>
  <tr>
    <td width="50%"><strong>Bokeh · Olympic medalist records</strong><br><a href="assets/previews/bokeh-olympic.png"><img src="assets/previews/bokeh-olympic.png" alt="Olympic medalist dashboard with country, year and season controls"></a></td>
    <td width="50%"><strong>Streamlit · Salary, rating and team</strong><br><a href="assets/previews/streamlit-dashboard.png"><img src="assets/previews/streamlit-dashboard.png" alt="NBA 2K20 dashboard with a team-colored salary and rating scatter plot"></a></td>
  </tr>
</table>

## Project Objectives

- Explore and communicate patterns, distributions and relationships in data.
- Apply appropriate visualization techniques to different analytical problems.
- Perform data preprocessing, filtering, grouping and aggregation.
- Compare statistical distributions and measures of uncertainty.
- Create multivariate and interactive visualizations.
- Develop user-driven analytical dashboards.

## Visualization Modules

| Module | Library | Dataset | Focus |
| --- | --- | --- | --- |
| 01 | Matplotlib | NBA 2K20 | Exploratory and static visualization |
| 02 | Seaborn | Bicycle Retail Sales | Statistical data visualization |
| 03 | Bokeh | NBA 2K20 & Olympic Games | Interactive visualization |
| 04 | Streamlit & Plotly | NBA 2K20 | Analytical dashboard development |

### 01. Matplotlib — Exploratory Data Visualization

Exploratory analysis of NBA 2K20 player attributes, team characteristics, salaries, draft information and player ratings.

The notebook demonstrates 16 analytical sections covering:

- Histograms and two-dimensional histograms
- Hexbin plots
- Vertical and horizontal bar charts
- Grouped and stacked bar charts
- Pie charts and subplot layouts
- Line charts and combined visualizations
- Variability and range visualization
- Scatter and bubble plots
- Heatmaps
- Radar charts
- Animated visualizations

[Explore the Matplotlib notebook](notebooks/01_matplotlib.ipynb)

### 02. Seaborn — Statistical Data Visualization

Statistical exploration of bicycle retail sales, focusing on customer demographics, product categories, geographical markets, revenue and profitability.

The notebook demonstrates 13 analytical sections covering:

- Relational and categorical plots
- Faceted visualizations
- Histograms and distribution plots
- Kernel density estimation (KDE)
- Empirical cumulative distribution functions (ECDF)
- Joint plots and marginal distributions
- Pairwise relationships
- Box plots and categorical comparisons
- Statistical error bars and uncertainty visualization

Particular attention is given to the comparison of standard deviation, standard error, confidence intervals and percentile intervals.

[Explore the Seaborn notebook](notebooks/02_seaborn.ipynb)

### 03. Bokeh — Interactive Data Visualization

Interactive exploration of NBA 2K20 player characteristics and historical Olympic athlete data.

The module contains four analytical sections demonstrating:

- Interactive scatter plots
- Customized hover tools and toolbars
- Linked visualizations
- Interactive legends
- Widget-based data filtering
- Dynamic visualizations with Python callbacks
- Server-based Olympic medalist analysis

The Olympic visualization allows users to explore historical medal-winning athlete records by country and selected time range.

[Explore the Bokeh notebook](notebooks/03_bokeh.ipynb)

### 04. Streamlit — Interactive Analytical Dashboards

Development of three web-based applications for interactive NBA 2K20 data exploration, with increasing levels of analytical functionality.

| Application | Description |
| --- | --- |
| Basic Data Explorer | CSV upload, tabular data exploration and numerical distributions |
| Interactive Dashboard | Dynamic filtering, categorical grouping and statistical visualization |
| Advanced Dashboard | Multivariate analysis, configurable charts and interactive Plotly visualizations |

The applications demonstrate how Python-based analyses can be transformed into accessible analytical interfaces without requiring a traditional web development stack.

[Explore the Streamlit notebook](notebooks/04_streamlit.ipynb)

## Datasets

### NBA 2K20 Player Dataset

Player-level data covering overall ratings, physical attributes, salaries, team affiliations, nationality, playing positions and draft history.

- File: `dane_nba2k20.csv`
- Used in: Matplotlib, Bokeh and Streamlit
- Source: [NBA 2K20 Player Dataset — Kaggle](https://www.kaggle.com/datasets/isaienkov/nba2k20-player-dataset)

Player ratings represent attributes from the NBA 2K20 video game and should not be interpreted as observed on-court performance statistics.

### Bicycle Retail Sales Dataset

Transactional retail data containing customer demographics, geographical information, product categories, order quantities, costs, revenues and profits.

- File: `dane_rowery.csv`
- Used in: Seaborn

### Olympic Athlete Events Dataset

Historical Olympic athlete-level records containing demographic information, national Olympic committees, sports, events and medal outcomes.

- File: `athlete_events_pd.csv`
- Used in: Bokeh

Medal-winning athlete records do not necessarily correspond to official country-level medal totals, particularly for team events.

## Technology Stack

| Technology | Application |
| --- | --- |
| Python | Core programming language |
| Pandas | Data manipulation and aggregation |
| NumPy | Numerical operations |
| Matplotlib | Static and animated visualizations |
| Seaborn | Statistical visualization |
| Bokeh | Interactive visualizations |
| Streamlit | Analytical web applications |
| Plotly | Interactive charts and dashboard components |
| Jupyter Notebook | Interactive analysis and documentation |

## Repository Structure

```text
repository/
├── data/
│   ├── dane_nba2k20.csv
│   ├── dane_rowery.csv
│   ├── athlete_events_pd.csv
│   └── README.md
│
├── notebooks/
│   ├── 01_matplotlib.ipynb
│   ├── 02_seaborn.ipynb
│   ├── 03_bokeh.ipynb
│   └── 04_streamlit.ipynb
│
├── apps/
│   ├── 01_data_explorer.py
│   ├── 02_interactive_dashboard.py
│   ├── 03_advanced_dashboard.py
│   └── olympic_medal_dashboard.py
│
├── assets/
│   └── previews/
│
├── requirements.txt
├── AGENTS.md
├── .gitignore
└── README.md
```

## Getting Started

Tested on Windows with Python 3.13.4.

### 1. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run Jupyter Notebook

```bash
jupyter notebook
```

Navigate to the `notebooks/` directory and open the selected notebook.

### 4. Run Streamlit applications

Open the app in your browser and upload [the bundled NBA 2K20 CSV](data/dane_nba2k20.csv) in each app.

Basic Data Explorer:

```bash
streamlit run apps/01_data_explorer.py
```

Interactive Dashboard:

```bash
streamlit run apps/02_interactive_dashboard.py
```

Advanced Dashboard:

```bash
streamlit run apps/03_advanced_dashboard.py
```

### 5. Run the Bokeh application

```bash
bokeh serve --show apps/olympic_medal_dashboard.py
```

Interactive visualizations and server-based applications may require local execution, as GitHub provides a static preview of Jupyter notebooks.

## Key Skills Demonstrated

- Exploratory Data Analysis (EDA)
- Data preprocessing and transformation
- Statistical data visualization
- Distribution and relationship analysis
- Multivariate data exploration
- Interactive visualization
- Dashboard development
- Analytical communication and data storytelling

---

*Developed as part of graduate-level Applied Computer Science studies, specializing in Data Science.*