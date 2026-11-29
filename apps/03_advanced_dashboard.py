import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(layout="wide", page_title="NBA 2K20 – Advanced Dashboard")


@st.cache_data
def load_data(file):
    df_raw = pd.read_csv(file)
    df = df_raw[df_raw["version"] == "NBA2k20"].copy()
    df = df.dropna(subset=["team"])
    df["salary"] = (
        df["salary"].astype(str).str.replace("$", "", regex=False).astype(float)
    )
    df["salary_mln"] = df["salary"] / 1_000_000
    df["height_m"] = df["height"].apply(
        lambda x: float(x.split("/")[1]) if isinstance(x, str) and "/" in x else np.nan
    )
    df["weight_kg"] = df["weight"].apply(
        lambda x: (
            float(x.split("/")[1].replace("kg.", ""))
            if isinstance(x, str) and "/" in x
            else np.nan
        )
    )
    df["b_day"] = pd.to_datetime(df["b_day"], format="%m/%d/%y")
    df["age"] = 2020 - df["b_day"].dt.year
    df["college"] = df["college"].fillna("Missing")
    df = df.drop(columns=["height", "weight"])
    df = df.reset_index(drop=True)
    return df


st.title("NBA 2K20 Advanced Multidimensional Dashboard")

uploaded_file = st.file_uploader("Upload a CSV file", type="csv")

if uploaded_file is None:
    st.info("Upload a CSV file to begin.")
    st.stop()

df = load_data(uploaded_file)

st.sidebar.header("Filters")

categorical_cols = ["team", "position", "country"]
numeric_cols = df.select_dtypes(include="number").columns.tolist()
field_labels = {
    "rating": "Overall rating",
    "salary": "Salary (USD)",
    "salary_mln": "Salary (USD millions)",
    "height_m": "Height (m)",
    "weight_kg": "Weight (kg)",
    "age": "Age (years)",
    "draft_year": "Draft year",
    "team": "Team",
    "position": "Position",
    "country": "Country",
    "full_name": "Player",
}


def field_label(column):
    return field_labels.get(column, column.replace("_", " ").capitalize())


cat_col = st.sidebar.selectbox("Category", categorical_cols)
cat_values = st.sidebar.multiselect(
    "Select values",
    df[cat_col].dropna().unique(),
    default=df[cat_col].dropna().unique()[:5],
)

num_col = st.sidebar.selectbox("Numeric field", numeric_cols, format_func=field_label)
min_val = float(df[num_col].min())
max_val = float(df[num_col].max())
num_range = st.sidebar.slider("Range", min_val, max_val, (min_val, max_val))

df_filtered = df[
    (df[cat_col].isin(cat_values))
    & (df[num_col] >= num_range[0])
    & (df[num_col] <= num_range[1])
]

if df_filtered.empty:
    st.warning("No players match these filters. Adjust the sidebar selections.")
    st.stop()

st.subheader("Summary")
k1, k2, k3 = st.columns(3)
k1.metric("Players", len(df_filtered))
k2.metric("Mean overall rating", round(df_filtered["rating"].mean(), 2))
k3.metric("Mean salary (USD millions)", round(df_filtered["salary_mln"].mean(), 2))
st.divider()

st.subheader("Visual Analysis")

plot_type = st.radio("Chart type", ["Histogram", "Scatter", "Boxplot"], horizontal=True)

col1, col2 = st.columns(2)
default_x = "rating" if "rating" in numeric_cols else numeric_cols[0]
default_y = "salary_mln" if "salary_mln" in numeric_cols else numeric_cols[1]

with col1:
    x_col = st.selectbox(
        "X-axis variable",
        numeric_cols,
        index=numeric_cols.index(default_x),
        format_func=field_label,
    )

with col2:

    if plot_type == "Histogram":
        st.info("Histogram height represents player count.")
        y_col = default_y
    else:
        y_col = st.selectbox(
            "Y-axis variable",
            numeric_cols,
            index=numeric_cols.index(default_y),
            format_func=field_label,
        )

st.subheader("Chart Appearance")
col3, col4, col5 = st.columns(3)
with col3:
    color = st.color_picker("Base color", "#1f77b4")
with col4:
    hue = st.selectbox("Color grouping", [None] + categorical_cols)
with col5:
    grid = st.checkbox("Gridlines", True)

tab1, tab2, tab3 = st.tabs(["Chart", "Statistics", "Ranking"])

with tab1:
    if plot_type == "Histogram":
        df_plot = df_filtered.dropna(subset=[x_col])
    else:
        df_plot = df_filtered.dropna(subset=[x_col, y_col])

    if df_plot.empty:
        st.warning("No plottable records for the selected variables.")
        st.stop()

    if plot_type == "Histogram":
        if hue:
            fig = px.histogram(df_plot, x=x_col, color=hue, nbins=30)
        else:
            fig = px.histogram(
                df_plot, x=x_col, nbins=30, color_discrete_sequence=[color]
            )

    elif plot_type == "Scatter":
        if x_col == y_col:
            st.warning("Select different variables for the scatter plot axes.")
            st.stop()
        if hue:
            fig = px.scatter(
                df_plot, x=x_col, y=y_col, color=hue, hover_data=["full_name", "team"]
            )
        else:
            fig = px.scatter(
                df_plot,
                x=x_col,
                y=y_col,
                color_discrete_sequence=[color],
                hover_data=["full_name", "team"],
            )

    elif plot_type == "Boxplot":

        if hue:
            fig = px.box(df_plot, x=x_col, y=y_col, color=hue)
        else:
            fig = px.box(df_plot, x=x_col, y=y_col, color_discrete_sequence=[color])

    fig.update_layout(
        xaxis_title=field_label(x_col),
        yaxis_title="Player count" if plot_type == "Histogram" else field_label(y_col),
        legend_title=field_labels.get(hue),
        xaxis_showgrid=grid,
        yaxis_showgrid=grid,
    )

    st.plotly_chart(fig)

with tab2:
    st.subheader("Overall Statistics")
    with st.expander("Summary for all numeric fields"):
        st.dataframe(df_filtered.describe().round(2), width="stretch")

    st.subheader("Selected Variable Statistics")
    if plot_type == "Histogram":
        stats = df_filtered[[x_col]].describe().round(2)
    else:
        stats = df_filtered[[x_col, y_col]].describe().round(2)
    st.dataframe(stats, width="stretch")

with tab3:
    st.subheader("Top Players")
    sort_col = st.selectbox("Rank by", numeric_cols, format_func=field_label)
    top_n = st.slider("Number of players", 5, 30, 10)

    top_players = df_filtered.sort_values(sort_col, ascending=False).head(top_n)
    ranking_columns = list(
        dict.fromkeys(["full_name", "team", "rating", "salary_mln", sort_col])
    )
    st.dataframe(
        top_players[ranking_columns],
        width="stretch",
        column_config={column: field_label(column) for column in ranking_columns},
    )
