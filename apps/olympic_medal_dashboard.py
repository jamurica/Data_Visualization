from pathlib import Path

import pandas as pd
from bokeh.io import curdoc
from bokeh.layouts import column, row
from bokeh.models import (
    AutocompleteInput,
    ColumnDataSource,
    HelpButton,
    HoverTool,
    RadioButtonGroup,
    RangeSlider,
    Tooltip,
)
from bokeh.plotting import figure

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "athlete_events_pd.csv"


def modify_doc(doc):
    df_oly = pd.read_csv(DATA_PATH)
    df_medals = df_oly.dropna(subset=["Medal"])[
        ["Year", "NOC", "Medal", "Season"]
    ].copy()
    noc_codes = df_medals["NOC"].unique().tolist()
    noc_codes.sort()

    noc_input = AutocompleteInput(
        title="NOC code", completions=noc_codes, value="USA", width=200
    )

    first_year = df_medals["Year"].min()
    year_slider = RangeSlider(
        title="Year range (updates on release)",
        start=first_year,
        end=df_medals["Year"].max(),
        value=(1920, 2016),
        step=2,
        width=300,
    )

    season_radio = RadioButtonGroup(
        labels=["All seasons", "Summer", "Winter"], active=0, width=300
    )

    help_button = HelpButton(
        tooltip=Tooltip(
            content="Enter a three-letter NOC code such as POL, USA or GER.",
            position="right",
        )
    )

    source = ColumnDataSource(data=dict(Year=[], Gold=[], Silver=[], Bronze=[]))

    def update_data(attr, old, new):
        noc = noc_input.value
        start_year, end_year = year_slider.value
        season_index = season_radio.active

        temp_df = df_medals[
            (df_medals["NOC"] == noc)
            & (df_medals["Year"] >= start_year)
            & (df_medals["Year"] <= end_year)
        ]

        if season_index == 1:
            temp_df = temp_df[temp_df["Season"] == "Summer"]
        elif season_index == 2:
            temp_df = temp_df[temp_df["Season"] == "Winter"]

        if not temp_df.empty:
            medal_counts = (
                temp_df.groupby(["Year", "Medal"])
                .size()
                .unstack(fill_value=0)
                .reset_index()
            )

            for medal_type in ["Gold", "Silver", "Bronze"]:
                if medal_type not in medal_counts.columns:
                    medal_counts[medal_type] = 0

            source.data = {
                "Year": medal_counts["Year"],
                "Gold": medal_counts["Gold"],
                "Silver": medal_counts["Silver"],
                "Bronze": medal_counts["Bronze"],
            }
        else:
            source.data = dict(Year=[], Gold=[], Silver=[], Bronze=[])

    noc_input.on_change("value", update_data)
    year_slider.on_change("value_throttled", update_data)
    season_radio.on_change("active", update_data)

    p = figure(
        title="Olympic Medal Records by Year",
        x_axis_label="Olympic year",
        y_axis_label="Medalist records",
        width=850,
        height=450,
    )

    bar_width = 1.5
    p.x_range.bounds = (first_year - bar_width / 2, None)
    p.y_range.bounds = (0, None)

    medal_types = ["Bronze", "Silver", "Gold"]
    colors = ["#cd7f32", "#c0c0c0", "#ffd700"]

    p.vbar_stack(
        medal_types,
        x="Year",
        width=bar_width,
        color=colors,
        source=source,
        legend_label=["Bronze", "Silver", "Gold"],
    )

    p.add_tools(
        HoverTool(
            tooltips=[
                ("Year", "@Year"),
                ("Gold", "@Gold"),
                ("Silver", "@Silver"),
                ("Bronze", "@Bronze"),
            ]
        )
    )

    p.legend.location = "top_left"

    update_data(None, None, None)

    controls = column(row(noc_input, help_button), year_slider, season_radio)
    dashboard = column(controls, p)

    doc.add_root(dashboard)


document = curdoc()
if document.session_context is not None:
    modify_doc(document)
