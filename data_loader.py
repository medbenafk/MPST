import pandas as pd
import numpy as np
from datetime import datetime

def convert_date(x):
    months = {"Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6, "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12}
    components = x.split(" ")
    month = months[components[0]]
    day = int(components[1][:-1])
    year = int(components[2])
    return datetime(year, month, day).date()


class DataLoader:
    def __init__(self):
        self.usd_mad = self.load_usd_mad_data()
        self.masi = self.load_masi_data()
        self.gold = self.load_gold_data()
        self.msci = self.load_msci_data()
        self.masi, self.gold = self.masi.align(self.gold, join='outer', axis=0)
        self.masi, self.msci = self.masi.align(self.msci, join='outer', axis=0)

        self.gold = self.gold.ffill()
        self.msci = self.msci.ffill()
        self.masi = self.masi.ffill()

        self.bond = self.load_bonds_data(self.masi.index)

    # these return normalized data, should probably rename them
    def get_masi_data(self):
        return self.masi / self.masi.iat[0]
    def get_msci_data(self):
        return self.msci / self.msci.iat[0]
    def get_bond_data(self):
        return self.bond / self.bond.iat[0]
    def get_gold_data(self):
        return self.gold / self.gold.iat[0]
    
    def load_usd_mad_data(self):
        usd_mad = pd.read_csv("data/USD_to_MAD.txt", sep="\t", index_col=0)
        usd_mad = usd_mad.iloc[::-1]
        usd_mad = usd_mad["Price"]
        usd_mad.index = pd.to_datetime(usd_mad.index.map(lambda x: convert_date(x)))
        usd_mad = usd_mad["2002-01-04":]  
        return usd_mad

    def load_masi_data(self):
        masi = pd.read_csv("data/masi_data.txt", sep="\t", index_col=0)
        masi = masi.iloc[::-1]
        masi = masi["Price"]
        masi = masi.map(lambda x: float(x.replace(',', '')))
        masi.index = pd.to_datetime(masi.index.map(lambda x: convert_date(x)))
        masi = masi["2002-01-04":]
        return masi

    def load_gold_data(self):
        gold = pd.read_csv("data/gold_data.txt", sep="\t", index_col=0)
        gold = gold.iloc[::-1]
        gold = gold["Price"]
        gold = gold.map(lambda x: float(x.replace(',', '')))
        gold.index = pd.to_datetime(gold.index.map(lambda x: convert_date(x)))
        gold = gold["2002-01-04":]
        return gold * self.usd_mad

    def load_msci_data(self):
        msci = pd.read_csv("data/clean_world_data.txt", sep="\t", index_col=0)
        msci = msci.iloc[::-1]
        msci = msci["Adj Close"]
        msci = msci.map(lambda x: float(x.replace(',', '')))
        msci.index = pd.to_datetime(msci.index.map(lambda x: convert_date(x)))
        msci = msci["2002-01-04":]  
        return msci * self.usd_mad

    def load_bonds_data(self, dates):
        bond_return_annual = 0.05
        bond_daily_growth = (1 + bond_return_annual) ** (1/252)
        bond = pd.Series(
            [bond_daily_growth ** i for i in range(len(dates))],
            index=dates
        )
        return bond
