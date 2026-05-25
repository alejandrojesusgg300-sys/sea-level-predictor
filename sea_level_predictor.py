import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():

    df = pd.read_csv("epa-sea-level.csv")

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.scatter(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # Primera línea
    res = linregress(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    years_extended = pd.Series(range(1880, 2051))

    ax.plot(
        years_extended,
        res.intercept + res.slope * years_extended,
        'r'
    )

    # Segunda línea desde 2000
    df_recent = df[df["Year"] >= 2000]

    res_recent = linregress(
        df_recent["Year"],
        df_recent["CSIRO Adjusted Sea Level"]
    )

    years_recent = pd.Series(range(2000, 2051))

    ax.plot(
        years_recent,
        res_recent.intercept + res_recent.slope * years_recent,
        'green'
    )

    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    fig.savefig("sea_level_plot.png")

    return fig