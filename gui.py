import tkinter as tk
import pandas as pd
from tkinter import ttk
from tkinter import messagebox
from tkcalendar import DateEntry
from matplotlib.figure import Figure
import matplotlib.dates as mdates
import numpy as np
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg,
NavigationToolbar2Tk)
from simulator import Simulator
from datetime import date
from datetime import datetime

'''
MAJOR_EVENTS = {
    "Moroccan Drought 2007": (date(2007, 1, 1), date(2007, 6, 30)),
    "Global Financial Crisis": (date(2008, 9, 15), date(2009, 3, 31)),
    "Arab Spring": (date(2011, 1, 1), date(2011, 12, 31)),
    "Eurozone Crisis": (date(2011, 7, 1), date(2012, 12, 31)),
    "COVID Crash": (date(2020, 2, 19), date(2020, 4, 7)),
    "MAD Float": (date(2022, 7, 1), date(2023, 1, 31)),
}
'''

MAJOR_EVENTS = {
    "Moroccan Drought 2007": ("2007-01-01", "2007-06-30"),
    "Global Financial Crisis": ("2008-09-15", "2009-03-31"),
    "Arab Spring": ("2011-01-01", "2011-12-31"),
    "Eurozone Crisis": ("2011-07-01", "2012-12-31"),
    "COVID Crash": ("2020-02-19", "2020-04-07"),
    "MAD Float": ("2022-07-01", "2023-01-31"),
}

class Gui:
    def __init__(self):
        self.simulator = Simulator()
        self.y_data = None
        self.x_data = None
        self.window = tk.Tk()
        self.window.title("Moroccan portfolio stress tester")
        self.window.geometry("800x600")

        self.masi_weight = tk.DoubleVar(value = 0.3)
        self.make_weight_slider("Masi", 0.0, 0.1, self.masi_weight)

        self.gold_weight = tk.DoubleVar(value = 0.3)
        self.make_weight_slider("Gold", 0.0, 0.2, self.gold_weight)

        self.msci_weight = tk.DoubleVar(value = 0.3)
        self.make_weight_slider("MSCI", 0.0, 0.3, self.msci_weight)

        self.bond_weight = tk.DoubleVar(value = 0.3)
        self.make_weight_slider("Bonds", 0.0, 0.4, self.bond_weight)

        self.start_date = DateEntry(self.window)
        self.make_date_picker("Start date", 0.0, 0.6, self.start_date)
        self.end_date = DateEntry(self.window)
        self.make_date_picker("End date", 0.0, 0.7, self.end_date)


        event_label = ttk.Label(self.window, text="Event picker")
        self.event_picker = ttk.Combobox(self.window,
                                    values=list(MAJOR_EVENTS.keys()))

        self.event_picker.bind("<<ComboboxSelected>>", self.on_event_picked)

        event_label.place(relx=0.0, rely=0.50)
        self.event_picker.place(relx=0.0, rely=0.54)

        simulate_button = ttk.Button(self.window,
                                     text="Simulate",
                                     command = self.simulate)
        simulate_button.place(relx=0.01, rely = 0.9)

        self.plot()

    def on_event_picked(self, event):
        e = self.event_picker.get()
        start_date, end_date = MAJOR_EVENTS[e] 
        self.start_date.set_date(datetime.fromisoformat(start_date))
        self.end_date.set_date(datetime.fromisoformat(end_date))

    def make_date_picker(self, name, start_x, start_y, variable):
        date_label = ttk.Label(self.window, text=name)
        date_label.place(relx = start_x+0.0, rely = start_y)
        variable.place(relx=start_x+0.0, rely=start_y+0.03)

    def make_weight_slider(self, asset, start_x, start_y, variable):
        label = ttk.Label(self.window, text=asset + " weight")
        entry = ttk.Entry(self.window, textvariable = variable)
        slider = ttk.Scale(self.window, 
                           command = lambda val: variable.set(round(float(val), 2)),
                           variable = variable)

        label.place(relx=start_x+0.0, rely=start_y+0.0)
        entry.place(relx=start_x+0.0, rely=start_y+0.05, width=35)
        slider.place(relx=start_x+0.05, rely=start_y+0.05, height=18)

    def plot(self, x=None, y=None, total_return=0, max_dd=0):
        fig = Figure(figsize = (5, 5), dpi = 100)
        canvas = FigureCanvasTkAgg(fig, master = self.window)
        canvas.draw()
        canvas.get_tk_widget().place(relx=0.3, rely=0.03)

        toolbarFrame = tk.Frame(self.window)
        toolbarFrame.place(relx=0.3, rely=0.91)
        toolbar = NavigationToolbar2Tk(canvas, toolbarFrame)
        toolbar.update()

        if x is not None and y is not None:
            plot1 = fig.add_subplot(111)
            plot1.plot(x, y)

            locator = mdates.AutoDateLocator(minticks=3, maxticks=7)
            formatter = mdates.ConciseDateFormatter(locator)
            plot1.xaxis.set_major_locator(locator)
            plot1.xaxis.set_major_formatter(formatter)

            fig.supxlabel("time")
            fig.supylabel("performance")
            fig.suptitle("protfolio performance over time")
            fig.text(0.6, 0.9, f"total return: {total_return:0.3f}",
            color='green')
            fig.text(0.15, 0.9, f"max dropdown: {max_dd:0.3f}", color='blue')

    def simulate(self):
        start_date = self.convert_tk_date(self.start_date.get())
        end_date = self.convert_tk_date(self.end_date.get())
        print(start_date, end_date)
        if not self.validate_dates(start_date, end_date):
           messagebox.showerror("Invalid dates", "Dates are either out of range or don't make sens.")
           return
        ws = (self.masi_weight.get(), self.gold_weight.get(), 
            self.msci_weight.get(),  self.bond_weight.get())
        if not np.isclose(sum(ws), 1):
               messagebox.showerror(self.window, message="Weights must add up to 1")
               return
        self.simulator.update_weights(gold_w=self.gold_weight.get(), 
                                      masi_w=self.masi_weight.get(),
                                      msci_w=self.msci_weight.get(),
                                      bond_w=self.bond_weight.get(),
                                      )
        portfolio, total_return, max_dd = self.simulator.run_scenario(start_date, end_date)
        self.plot(portfolio.index, portfolio.values, total_return, max_dd)

    def run(self):
        self.window.mainloop()

    def convert_tk_date(self, date):
        date = date.split('/')
        month, day, year = int(date[0]), int(date[1]), int(date[2])
        year += 2000
        return f'{year}-{month:02d}-{day:02d}'

    def validate_dates(self, start, end):
        try:
            start = datetime.fromisoformat(start) 
            end = datetime.fromisoformat(end) 
            min_date = datetime(2002, 1, 4)
            max_date = datetime(2025, 10, 31)
            return min_date <= start < end <= max_date
        except ValueError:
            return False
