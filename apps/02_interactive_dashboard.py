import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(layout="wide", page_title="NBA 2k20 Dashboard")
sns.set_theme(style="whitegrid")


@st.cache_data
def load_and_clean_data(file):
    df_raw = pd.read_csv(file)
    df = df_raw[df_raw["version"] == "NBA2k20"].copy()
    df = df.dropna(subset=["team"])

    df["salary"] = (
        df["salary"].astype(str).str.replace("$", "", regex=False).astype(float)
    )
    df["salary"] = df["salary"] / 1000000
    df = df.rename(columns={"salary": "salary_mln_usd"})

    df["height_m"] = df["height"].apply(
        lambda x: (
            float(x.split("/")[1].strip())
            if isinstance(x, str) and "/" in x
            else np.nan
        )
    )
    df["weight_kg"] = df["weight"].apply(
        lambda x: (
            float(x.split("/")[1].replace("kg.", "").strip())
            if isinstance(x, str) and "/" in x
            else np.nan
        )
    )

    df["b_day"] = pd.to_datetime(df["b_day"], format="%m/%d/%y")
    df["age"] = 2020 - df["b_day"].dt.year
    df["jersey"] = (
        df["jersey"].astype(str).str.replace("#", "", regex=False).astype(int)
    )
    df["college"] = df["college"].fillna("College unavailable")

    df = df.drop(columns=["height", "weight"])
    df = df.reset_index(drop=True)
    return df


st.title("NBA 2K20 Interactive Analytical Dashboard")

uploaded_file = st.file_uploader("Upload dane_nba2k20.csv", type="csv")

if uploaded_file is not None:
    df = load_and_clean_data(uploaded_file)

    st.sidebar.header("Data Filters")

    categorical_cols = ["position", "team", "country", "college"]
    selected_cat = st.sidebar.selectbox("Group by", categorical_cols)

    unique_cat_values = df[selected_cat].dropna().unique().tolist()

    selected_cat_values = st.sidebar.multiselect(
        f"Select values for {selected_cat}",
        unique_cat_values,
        default=unique_cat_values[:3],
    )

    numerical_cols = ["salary_mln_usd", "rating", "age", "height_m", "weight_kg"]
    selected_num = st.sidebar.selectbox("Variable", numerical_cols)

    min_val = float(df[selected_num].min())
    max_val = float(df[selected_num].max())

    selected_range = st.sidebar.slider(
        f"Range for {selected_num}",
        min_value=min_val,
        max_value=max_val,
        value=(min_val, max_val),
    )

    df_filtered = df[
        (df[selected_cat].isin(selected_cat_values))
        & (df[selected_num] >= selected_range[0])
        & (df[selected_num] <= selected_range[1])
    ]

    st.divider()

    if df_filtered.empty:
        st.warning("No players match these filters. Adjust the sidebar selections.")
    else:

        kpi1, kpi2, kpi3 = st.columns(3)
        kpi1.metric("Players", len(df_filtered))
        kpi2.metric(f"Mean {selected_num}", round(df_filtered[selected_num].mean(), 2))
        kpi3.metric(
            f"Maximum {selected_num}", round(df_filtered[selected_num].max(), 2)
        )

        st.divider()

        col_chart, col_table = st.columns([3, 2])

        with col_chart:
            st.subheader(f"{selected_num} by {selected_cat}")
            fig, ax = plt.subplots(figsize=(10, 6))

            sns.boxplot(
                data=df_filtered,
                x=selected_cat,
                y=selected_num,
                hue=selected_cat,
                ax=ax,
                palette="Set2",
                legend=False,
            )

            plt.xticks(rotation=45, ha="right")
            ax.set_xlabel(selected_cat.capitalize(), fontsize=12)
            ax.set_ylabel(selected_num.capitalize(), fontsize=12)

            st.pyplot(fig)

            plt.close(fig)

        with col_table:
            st.subheader("Filtered Players")

            cols_to_show = ["full_name", selected_cat, selected_num, "team"]

            cols_to_show = list(dict.fromkeys(cols_to_show))
            st.dataframe(df_filtered[cols_to_show], width="stretch")

else:
    st.info("Upload a CSV file to begin.")
