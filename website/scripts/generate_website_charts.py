"""Generate the website's charts from the original bike-sharing CSV files."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap


WEBSITE = Path(__file__).resolve().parents[1]
ROOT = WEBSITE.parent
OUTPUT = WEBSITE / "website-charts"
PAPER = "#f3eee4"
NAVY = "#24384b"
BRONZE = "#a77d56"
GRID = "#d5cbbd"


def setup_plot():
    plt.rcParams.update({
        "figure.facecolor": PAPER,
        "axes.facecolor": PAPER,
        "axes.edgecolor": "#afa292",
        "axes.labelcolor": NAVY,
        "text.color": NAVY,
        "xtick.color": NAVY,
        "ytick.color": NAVY,
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "svg.fonttype": "none",
    })


def finish(fig, ax, name):
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUTPUT / f"{name}.svg", bbox_inches="tight")
    plt.close(fig)


def bar_chart(data, labels, name, ylabel="Average daily rentals", label_format="%.0f"):
    fig, ax = plt.subplots(figsize=(9, 4))
    bars = ax.bar(range(len(data)), data, color=BRONZE, width=0.65)
    ax.set_xticks(range(len(labels)), labels, rotation=25 if len(labels) > 5 else 0, ha="right" if len(labels) > 5 else "center")
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, max(data) * 1.17)
    ax.yaxis.grid(True, color=GRID, alpha=0.75)
    ax.set_axisbelow(True)
    ax.bar_label(bars, fmt=label_format, padding=4, fontsize=9, color=NAVY)
    finish(fig, ax, name)


def line_chart(data, name):
    fig, ax = plt.subplots(figsize=(9, 4))
    colors = [BRONZE, NAVY] if isinstance(data, pd.DataFrame) else [NAVY]
    if isinstance(data, pd.DataFrame):
        for color, column in zip(colors, data.columns):
            ax.plot(data.index, data[column], label=column, color=color, marker="o", markersize=3, linewidth=2)
        ax.legend(frameon=False)
    else:
        ax.plot(data.index, data, color=colors[0], marker="o", markersize=3, linewidth=2)
    ax.set(xlabel="Hour of day", ylabel="Average rentals per observed hour", xticks=range(0, 24, 2), xlim=(0, 23), ylim=(0, None))
    ax.grid(color=GRID, alpha=0.75)
    finish(fig, ax, name)


def heatmap(data, name, xlabel, colorbar_label, cmap, vmin=None, vmax=None, annotate=False):
    fig, ax = plt.subplots(figsize=(10, 4.7) if not annotate else (7, 5))
    image = ax.imshow(data, aspect="auto", cmap=cmap, vmin=vmin, vmax=vmax)
    ax.set_yticks(range(len(data.index)), data.index)
    ax.set_xticks(range(len(data.columns)), data.columns, rotation=0 if not annotate else 30, ha="center" if not annotate else "right")
    ax.set_xlabel(xlabel)
    if annotate:
        for y in range(len(data.index)):
            for x in range(len(data.columns)):
                value = data.iloc[y, x]
                ax.text(x, y, f"{value:.2f}", ha="center", va="center", color="white" if abs(value) > 0.6 else NAVY, fontsize=9)
    fig.colorbar(image, ax=ax, label=colorbar_label)
    finish(fig, ax, name)


def main():
    setup_plot()
    OUTPUT.mkdir(exist_ok=True)
    day = pd.read_csv(ROOT / "bike_sharing_dataset" / "day.csv")
    hour = pd.read_csv(ROOT / "bike_sharing_dataset" / "hour.csv")

    line_chart(hour.groupby("hr")["cnt"].mean(), "hourly-demand")
    profile = hour.groupby(["hr", "workingday"])["cnt"].mean().unstack()
    profile = profile.rename(columns={0: "Non-working day", 1: "Working day"})
    line_chart(profile, "hourly-day-type")

    bar_chart(day.groupby("season")["cnt"].mean().reindex([1, 2, 3, 4]),
              ["1 · Winter", "2 · Spring", "3 · Summer", "4 · Fall"], "seasonal-demand")
    bar_chart(day.groupby("mnth")["cnt"].mean().reindex(range(1, 13)),
              ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], "monthly-demand")
    bar_chart(day.groupby("weathersit")["cnt"].mean().reindex([1, 2, 3]),
              ["Clear / partly cloudy", "Mist / cloudy", "Light rain / snow"], "weather-demand")

    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.scatter(day["temp"], day["cnt"], color=NAVY, alpha=0.34, s=12, edgecolors="none")
    ax.set(xlabel="Normalized temperature", ylabel="Daily rentals")
    ax.grid(color=GRID, alpha=0.75)
    ax.set_axisbelow(True)
    finish(fig, ax, "temperature-demand")

    correlation = day[["temp", "atemp", "hum", "windspeed", "cnt"]].corr()
    correlation.columns = correlation.index = ["Temp", "Feels like", "Humidity", "Wind", "Rentals"]
    diverging = LinearSegmentedColormap.from_list("navy-paper-bronze", [NAVY, PAPER, BRONZE])
    heatmap(correlation, "daily-correlations", "", "Pearson correlation", diverging, -1, 1, True)

    weekday_order = [1, 2, 3, 4, 5, 6, 0]
    weekday_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    bar_chart(day.groupby("weekday")["cnt"].mean().reindex(weekday_order), weekday_names, "weekday-demand")
    weekday_hour = hour.pivot_table(index="weekday", columns="hr", values="cnt", aggfunc="mean").reindex(weekday_order)
    weekday_hour.index = weekday_names
    sequential = LinearSegmentedColormap.from_list("paper-bronze-navy", [PAPER, "#c2a184", NAVY])
    heatmap(weekday_hour, "weekday-hourly", "Hour of day", "Average rentals per observed hour", sequential, 0)
    bar_chart(day.groupby("holiday")["cnt"].mean().reindex([0, 1]), ["Non-holiday", "Holiday"], "holiday-demand")
    bar_chart(day.groupby("workingday")["cnt"].mean().reindex([1, 0]), ["Working day", "Non-working day"], "working-day-demand")


if __name__ == "__main__":
    main()
