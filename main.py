import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def convert_date(x):
    #Oct 31, 2025
    months = {"Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6, "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12}
    components = x.split(" ")
    month = months[components[0]]
    day = int(components[1][:-1])
    year = int(components[2])
    return f"{year}-{month:02}-{day:02d}"

def load_masi_data():
    masi = pd.read_csv("masi_data.txt", sep="\t", index_col=0)
    masi = masi.iloc[::-1]
    masi = masi["Price"]
    masi = masi.map(lambda x: float(x.replace(',', '')))
    masi.index = masi.index.map(lambda x: convert_date(x))
    masi = masi["2002-01-04":]
    return masi

def load_gold_data():
    gold = pd.read_csv("gold_data.txt", sep="\t", index_col=0)
    gold = gold.iloc[::-1]
    gold = gold["Price"]
    gold = gold.map(lambda x: float(x.replace(',', '')))
    gold.index = gold.index.map(lambda x: convert_date(x))
    gold = gold["2002-01-04":]
    return gold

def load_msci_data():
    msci = pd.read_csv("clean_world_data.txt", sep="\t", index_col=0)
    msci = msci.iloc[::-1]
    msci = msci["Adj Close"]
    msci = msci.map(lambda x: float(x.replace(',', '')))
    msci.index = msci.index.map(lambda x: convert_date(x))
    msci = msci["2002-01-04":]  
    return msci

def load_bonds_data(dates):
    bond_return_annual = 0.05
    bond_daily_growth = (1 + bond_return_annual) ** (1/252)
    bond = pd.Series(
        [bond_daily_growth ** i for i in range(len(dates))],
        index=dates
    )
    return bond

def load_usd_mad_data():
    usd_mad = pd.read_csv("USD_to_MAD.txt", sep="\t", index_col=0)
    usd_mad = usd_mad.iloc[::-1]
    usd_mad = usd_mad["Price"]
    usd_mad.index = usd_mad.index.map(lambda x: convert_date(x))
    usd_mad = usd_mad["2002-01-04":]  
    return usd_mad

usd_mad = load_usd_mad_data()

masi = load_masi_data()
gold = load_gold_data() * usd_mad
msci = load_msci_data() * usd_mad

masi, gold = masi.align(gold, join='outer', axis=0)
masi, msci = masi.align(msci, join='outer', axis=0)

gold = gold.ffill()
msci = msci.ffill()
masi = masi.ffill()

bond = load_bonds_data(masi.index)


weights = {
    "MASI": 0.4,
    "Bonds": 0.3,
    "MSCI": 0.2,
    "Gold": 0.1
}

normalized_masi = masi / masi.iloc[0]
normalized_msci = msci / msci.iloc[0]
normalized_gold = gold / gold.iloc[0]
normalized_bond = bond / bond.iloc[0]


portfolio = (
    weights["MASI"] * normalized_masi +
    weights["Bonds"] * normalized_bond +
    weights["MSCI"] * normalized_msci +
    weights["Gold"] * normalized_gold
)

scenarios = {
    "GFC": ("2008-09-01", "2009-03-31"),
    "COVID": ("2020-02-19", "2020-03-23"),
    "MAD Float": ("2022-08-01", "2022-09-30")
}

for name, (start, end) in scenarios.items():
    sub = portfolio.loc[start:end]
    max_dd = (sub / sub.cummax() - 1).min()
    total_return = sub.iloc[-1] / sub.iloc[0] - 1
    print(f"{name}: Return = {total_return}, Max Drawdown = {max_dd}")