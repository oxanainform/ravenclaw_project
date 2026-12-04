"""Recreate the notebook's daily rental chart for the Conclusions page."""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from generate_website_charts import BRONZE, GRID, NAVY, OUTPUT, ROOT, finish, setup_plot


def main():
    setup_plot()
    OUTPUT.mkdir(exist_ok=True)
    day = pd.read_csv(ROOT / "bike_sharing_dataset" / "day.csv", parse_dates=["dteday"])
    series = day.set_index("dteday")["cnt"].sort_index()
    fig, ax = plt.subplots(figsize=(11, 4))
    ax.plot(series.index, series, color=NAVY, alpha=0.35, linewidth=1, label="Daily rentals")
    ax.plot(series.index, series.rolling(30).mean(), color=BRONZE, linewidth=2, label="30-day rolling mean")
    ax.set(xlabel="Date", ylabel="Daily rentals", ylim=(0, None))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.tick_params(axis="x", labelrotation=30)
    ax.grid(color=GRID, alpha=0.75)
    ax.set_axisbelow(True)
    ax.legend(frameon=False)
    finish(fig, ax, "daily-demand-over-time")


if __name__ == "__main__":
    main()
