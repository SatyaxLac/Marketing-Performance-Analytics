"""Render the channel comparison for the project overview (matplotlib==3.10.3)."""

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

from run import ROOT, build_scorecard


def main():
    fields, rows = build_scorecard()
    scorecard = [dict(zip(fields, row)) for row in rows]
    channels = [record for record in scorecard if record["dimension"] == "Channel"]
    channels.sort(key=lambda row: row["conversions"], reverse=True)
    panels = (("conversions", "Conversions", "{:,.0f}"),
              ("cost_per_conversion", "Spend per conversion", "{:.2f}"),
              ("roas", "Revenue per spend unit", "{:.2f}×"))
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.4), sharey=True)
    fig.subplots_adjust(left=.16, right=.97, bottom=.17, top=.70, wspace=.23)
    fig.text(.015, .91, "Channel volume and efficiency", fontsize=19, weight="bold", color="#132f41")
    week_count = sum(row["weeks"] for row in channels)
    fig.text(.015, .815, f"2023  |  {week_count} weekly observations  |  Rates use channel totals",
             fontsize=10, color="#415564")
    for ax, (key, label, fmt) in zip(axes, panels):
        values = [row[key] for row in channels]
        best = min(values) if key == "cost_per_conversion" else max(values)
        bars = ax.barh(range(len(values)), values, height=.45,
                       color=["#096658" if value == best else "#a9bec9" for value in values])
        ax.bar_label(bars, labels=[fmt.format(value) for value in values], padding=4, fontsize=9)
        ax.set_xlim(0, max(values) * 1.35)
        ax.set_title(label, loc="left", fontsize=10, weight="bold", pad=8)
        ax.xaxis.set_major_locator(MaxNLocator(nbins=3, integer=True))
        ax.tick_params(axis="both", length=0, labelcolor="#405463", labelsize=9)
        ax.spines[:].set_visible(False)
        ax.grid(axis="x", color="#e7eef1", linewidth=.6)
        ax.set_axisbelow(True)
    axes[0].set_yticks(range(len(channels)), [row["segment"] for row in channels])
    axes[0].invert_yaxis()
    fig.savefig(ROOT / "reports" / "channel-performance.png", dpi=180, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
