"""Generate the event calendar data and charts from the source CSV files."""

import json

import matplotlib.pyplot as plt
import pandas as pd

from generate_website_charts import BRONZE, NAVY, OUTPUT, PAPER, ROOT, WEBSITE, bar_chart, setup_plot


def main():
    setup_plot()
    OUTPUT.mkdir(exist_ok=True)
    events = pd.read_csv(ROOT / "public_events_dataset" / "Washington_DC_Events_2011_2012.csv")
    days = pd.read_csv(ROOT / "bike_sharing_dataset" / "day.csv")
    events["date"] = pd.to_datetime(events["date"], format="%Y-%m-%d", errors="raise")
    if events["event_name"].isna().any() or events["date"].isna().any():
        raise ValueError("Event dates and names must be present.")
    if not events["date"].dt.year.isin([2011, 2012]).all():
        raise ValueError("Event dates must be in the 2011–2012 calendar.")
    events["date"] = events["date"].dt.strftime("%Y-%m-%d")
    if not set(events["date"]).issubset(set(days["dteday"])):
        raise ValueError("Some event dates do not match the daily rental dataset.")

    events_by_date = events.groupby("date", sort=True)["event_name"].agg(list).to_dict()
    (WEBSITE / "events-data.js").write_text(
        "const eventsByDate = " + json.dumps(events_by_date, ensure_ascii=True, indent=2) + ";\n",
        encoding="utf-8",
    )

    days["has_event"] = days["dteday"].isin(events_by_date)
    stats = days.groupby("has_event")["cnt"].agg(["mean", "size"]).reindex([False, True])
    bar_chart(stats["mean"], ["No recorded event", "Recorded event"], "events-rental-comparison", label_format="%.2f")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.pie(
        stats["size"],
        labels=[f"No recorded event\n{stats.loc[False, 'size']} days",
                f"Recorded event\n{stats.loc[True, 'size']} days"],
        colors=[NAVY, BRONZE],
        autopct="%1.1f%%",
        textprops={"color": NAVY},
        wedgeprops={"edgecolor": PAPER, "linewidth": 2},
        pctdistance=0.75,
    )
    for text in ax.texts:
        if "%" in text.get_text():
            text.set_color("white")
    ax.set_aspect("equal")
    fig.tight_layout()
    fig.savefig(OUTPUT / "event-day-distribution.svg", bbox_inches="tight")
    plt.close(fig)
    print(stats)


if __name__ == "__main__":
    main()
