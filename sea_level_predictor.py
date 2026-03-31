import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data
    df = pd.read_csv("epa-sea-level.csv")

    # Scatter plot
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # First line of best fit (1880 → latest year)
    res = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])

    years_extended = pd.Series(range(1880, 2051))
    sea_level_pred = res.slope * years_extended + res.intercept

    plt.plot(years_extended, sea_level_pred, "r")

    # Second line of best fit (from year 2000 → latest)
    df_recent = df[df["Year"] >= 2000]

    res2 = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])

    years_recent = pd.Series(range(2000, 2051))
    sea_level_pred2 = res2.slope * years_recent + res2.intercept

    plt.plot(years_recent, sea_level_pred2, "green")

    # Labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    # Save plot
    plt.savefig("sea_level_plot.png")

    return plt.gca()