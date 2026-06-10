#!/usr/bin/env python3

"""Create a nice plot for gathered data."""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("results/data.csv", parse_dates=["Date"])
df = df.sort_values("Date")

fig, (ax1, ax3) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

ax1.plot(df["Date"], df["Price_KZT"], label="KASE Index (KZT)", color="blue", linewidth=1)
ax1.plot(df["Date"], df["usd/kzt"] * 10, label="USD / KZT (x10)", color="orange", linewidth=1, linestyle="--")
ax1.set_ylabel("Price (KZT)")
ax1.grid(True, alpha=0.3)
ax1.set_ylim(bottom=0)

ax2 = ax1.twinx()
ax2.plot(df["Date"], df["Price_USD"], label="KASE (USD)", color="green", linewidth=1, linestyle="--")
ax2.plot(df["Date"], df["Price_USD_2000"], label="KASE (USD, Year 2000)", color="green", linewidth=1)
ax2.set_ylabel("KASE (USD)")
ax2.set_ylim(bottom=0)

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left")

ax3.plot(df["Date"], df["SNP_USD"], label="S&P 500 (USD)", color="red", linewidth=1, linestyle="--")
ax3.plot(df["Date"], df["SNP_USD_2000"], label="S&P 500 (USD, Year 2000)", color="red", linewidth=1)
ax3.set_ylabel("S&P 500 (USD)")
ax3.set_xlabel("Date")
ax3.grid(True, alpha=0.3)
ax3.set_ylim(bottom=0)
ax3.legend(loc="upper left")

ax3.xaxis.set_major_locator(mdates.YearLocator(2))
ax3.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

fig.suptitle("KASE Index & S&P 500: In KZT, USD, and Year 2000 Dollars")
plt.tight_layout()
plt.savefig("results/plot.png", dpi=150, bbox_inches="tight")
plt.close()
