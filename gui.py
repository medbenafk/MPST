import tkinter as tk
import pandas as pd
from tkinter import ttk
from tkinter import messagebox
from tkcalendar import DateEntry
from matplotlib.figure import Figure
import matplotlib.dates as mdates
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg,
NavigationToolbar2Tk)
from simulator import Simulator
from datetime import date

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
        self.make_date_picker("Start date", 0.0, 0.5, self.start_date)
        self.end_date = DateEntry(self.window)
        self.make_date_picker("End date", 0.0, 0.6, self.end_date)

        simulate_button = ttk.Button(self.window,
                                     text="Simulate",
                                     command = self.simulate)
        simulate_button.place(relx=0.01, rely = 0.9)

        self.plot()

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

    def plot(self, x=None, y=None):
        fig = Figure(figsize = (5, 5), dpi = 100)
        canvas = FigureCanvasTkAgg(fig, master = self.window)
        canvas.draw()
        canvas.get_tk_widget().place(relx=0.3, rely=0.03)

        toolbarFrame = tk.Frame(self.window)
        toolbarFrame.place(relx=0.3, rely=0.91)
        toolbar = NavigationToolbar2Tk(canvas, toolbarFrame)
        toolbar.update()

        if x is not None and y is not None:
            x = pd.to_datetime(x)
            plot1 = fig.add_subplot(111)
            plot1.plot(x, y)
            locator = mdates.AutoDateLocator(minticks=3, maxticks=7)
            formatter = mdates.ConciseDateFormatter(locator)
            plot1.xaxis.set_major_locator(locator)
            plot1.xaxis.set_major_formatter(formatter)

    def simulate(self):
        start_date = self.convert_tk_date(self.start_date.get())
        end_date = self.convert_tk_date(self.end_date.get())
        if not self.validate_dates(start_date, end_date):
           msg = messagebox.Message(self.window, message="Dates don't make sens")
           msg.show()
           return
        if sum((self.masi_weight.get(),
            self.gold_weight.get(), 
            self.msci_weight.get(), 
            self.bond_weight.get())) != 1:
               msg = messagebox.Message(self.window, message="Weights don't make sens")
               msg.show()
               return
        self.simulator.update_weights(gold_w=self.gold_weight.get(), 
                                      masi_w=self.masi_weight.get(),
                                      msci_w=self.msci_weight.get(),
                                      bond_w=self.bond_weight.get(),
                                      )
        portfolio, total_return, max_dd = self.simulator.run_scenario(start_date, end_date)
        self.plot(portfolio.index, portfolio.values)

    def run(self):
        self.window.mainloop()

    def convert_tk_date(self, date):
        date = date.split('/')
        return f'20{int(date[2])}-{int(date[0]):02d}-{int(date[1]):02d}'

    def validate_dates(self, start, end):
        start = start.split('-')  
        end = end.split('-')
        start_date = date(int(start[0]), int(start[1]), int(start[2]))
        end_date = date(int(end[0]), int(end[1]), int(end[2]))
        return end_date > start_date and start_date >= date(2002, 3, 2) and end_date <= date(2025, 10, 31)
