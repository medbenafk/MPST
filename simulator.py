import pandas as pd
import numpy as np
from data_loader import DataLoader

class Simulator:
    masi_w = 0.0
    bond_w = 0.0
    msci__w = 0.0
    gold_w = 0.0

    def __init__(self, masi_w=0.4, bond_w=0.3, msci_w = 0.2, gold_w=0.1):
        self.masi_w = masi_w
        self.bond_w = bond_w
        self.gold_w = gold_w
        self.msci_w = msci_w

        self.data_loader = DataLoader()

        self.masi = self.data_loader.get_masi_data()
        self.msci = self.data_loader.get_msci_data() 
        self.gold = self.data_loader.get_gold_data() 
        self.bond = self.data_loader.get_bond_data() 

        self.portfolio = self.compute_portfolio()  

    def update_weights(self, masi_w=0, bond_w=0, msci_w = 0, gold_w=0):
        self.masi_w = masi_w
        self.bond_w = bond_w
        self.gold_w = gold_w
        self.msci_w = msci_w

        self.portfolio = self.compute_portfolio()

    def compute_portfolio(self):
        return (
            self.masi_w * self.masi +
            self.bond_w * self.bond +
            self.msci_w * self.msci +
            self.gold_w * self.gold
        )
    
    def run_scenario(self, start, end):
        sub = self.portfolio.loc[start: end]
        max_dd = (sub / sub.cummax() - 1).min()
        total_return = sub.iloc[-1] / sub.iloc[0] - 1
        return (sub, total_return, max_dd)

