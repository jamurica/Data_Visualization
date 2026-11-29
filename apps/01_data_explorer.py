import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import MaxNLocator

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


st.title("NBA 2K20 Basic Data Explorer")

st.write("Upload **dane_nba2k20.csv** to explore the dataset.")
uploaded_file = st.file_uploader("Upload a CSV file", type="csv")

if uploaded_file is not None:

    df = load_and_clean_data(uploaded_file)

    st.divider()
    st.subheader("Dataset Overview")

    st.write(f"**Rows:** {df.shape[0]}")
    st.write(f"**Columns:** {df.shape[1]}")

    st.write("**Available columns:**")
    st.write(", ".join(df.columns.tolist()))

    st.write("**First five records:**")
    st.dataframe(df.head())

    st.divider()
    st.subheader("Player Distributions")

    numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()

    selected_col = st.selectbox("Histogram variable", numeric_columns)

    fig, ax = plt.subplots(figsize=(10, 6))

    discrete_cols = ["age", "jersey", "draft_year", "draft_round", "draft_pick"]

    if selected_col in discrete_cols:

        sns.histplot(
            data=df, x=selected_col, discrete=True, kde=True, color="dodgerblue", ax=ax
        )
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    else:

        sns.histplot(
            data=df, x=selected_col, bins=30, kde=True, color="dodgerblue", ax=ax
        )

    ax.set_title(f"Distribution of {selected_col}", fontsize=14)
    ax.set_xlabel(selected_col, fontsize=12)
    ax.set_ylabel("Players", fontsize=12)

    st.pyplot(fig)

    plt.close(fig)
else:
    st.info("Upload a CSV file to begin.")
