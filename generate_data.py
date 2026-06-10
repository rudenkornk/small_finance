#!/usr/bin/env python3

"""Generate resulting nice data from raw sources."""

import pandas as pd

kase = pd.read_csv("data/kase.csv", thousands=",")
kase["Date"] = pd.to_datetime(kase["Date"])
kase = kase.sort_values("Date").reset_index(drop=True)

usd_kzt = pd.read_csv("data/usd_kzt.csv", thousands=",")
usd_kzt["Date"] = pd.to_datetime(usd_kzt["Date"])
usd_kzt = usd_kzt.sort_values("Date").reset_index(drop=True)

snp = pd.read_csv("data/snp.csv", thousands=",")
snp["Date"] = pd.to_datetime(snp["Date"])
snp = snp.sort_values("Date").reset_index(drop=True)

kase["Price_KZT"] = (kase["Open"] + kase["Price"]) / 2
usd_kzt["Rate_avg"] = (usd_kzt["Open"] + usd_kzt["Price"]) / 2
snp["SNP_Price"] = (snp["Open"] + snp["Price"]) / 2

merged = pd.merge_asof(kase, usd_kzt[["Date", "Rate_avg"]], on="Date", direction="backward")
merged = pd.merge_asof(merged, snp[["Date", "SNP_Price"]], on="Date", direction="backward")

inflation = pd.read_csv("data/inflation_data.csv")
year_mult = dict(zip(inflation["year"], inflation["amount"], strict=True))

inflation_mult = merged["Date"].dt.year.map(year_mult)

output = pd.DataFrame(
    {
        "Date": merged["Date"],
        "Price_KZT": merged["Price_KZT"],
        "Price_USD": merged["Price_KZT"] / merged["Rate_avg"],
        "Price_USD_2000": merged["Price_KZT"] / merged["Rate_avg"] / inflation_mult,
        "usd/kzt": merged["Rate_avg"],
        "usd/usd_2000": inflation_mult,
        "SNP_USD": merged["SNP_Price"],
        "SNP_USD_2000": merged["SNP_Price"] / inflation_mult,
    }
)

output.to_csv("results/data.csv", index=False)
