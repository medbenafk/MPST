import pandas as pd
import numpy as np
from data_loader import DataLoader
from gui import Gui

scenarios = {
    "GFC": ("2008-09-01", "2009-03-31"),
    "COVID": ("2020-02-19", "2020-03-23"),
    "MAD Float": ("2022-08-01", "2022-09-30")
}

gui = Gui()
gui.run()
