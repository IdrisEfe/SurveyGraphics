import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.container import BarContainer
import pandas as pd
import numpy as np
from typing import Dict

class Graph:

    WIDTH = 0.35
    FIG_SIZE = (10, 6)
    DOTS = 3

    df: pd.DataFrame
    df_columns: list
    lenght_of_variables: int
    x_positions: np.ndarray
    ax: plt.Axes
    fig: Figure
    #rects_s = []

    def __init__(self, database: Dict, width: float = WIDTH, fig_size: tuple = FIG_SIZE):
        self.df = pd.DataFrame(database)
        self.df_columns = self.df.columns.to_list()
        self.lenght_of_variables = len(self.df) - 1 # len(df_columns) - 1
        self.x_positions = np.arange(len(self.df['Labels']))
        self.fig, self.ax = plt.subplots(figsize = fig_size)

    def axing(self) -> list:
        '''if not (self.lenght_of_variables % 2):
            for i in range(self.lenght_of_variables/2):
                self.rects_s.append(self.ax.bar(self.x_positions - (((self.lenght_of_variables / 2 - i) * self.WIDTH) / 2)), self.WIDTH, )
            pass'''
        
        return [
                self.ax.bar(self.x_positions - self.WIDTH / 2, self.df[self.df_columns[1]], self.WIDTH, label=self.df_columns[1], color="lightcoral"),
                self.ax.bar(self.x_positions + self.WIDTH / 2, self.df[self.df_columns[2]], self.WIDTH, label=self.df_columns[2], color='skyblue')
        ]
    
    def ticking(self):
        self.ax.set_xticks(self.x_positions)
        self.ax.set_xticklabels(self.df[self.df_columns[0]])

    def addLegend(self):
        self.ax.legend()

    def autolabel(self, rects: BarContainer):
        for rect in rects:
            height = rect.get_height()
            self.ax.annotate('{0:.2f}'.format(height),
                        xy=(rect.get_x() + rect.get_width() / 2, height),
                        xytext=(0, 3),  # 3 nokta yukarıda
                        textcoords="offset points",
                        ha='center', va='bottom')
            
    def tight_layout(self):
        plt.tight_layout()
            
    def show(self):
        plt.show()

