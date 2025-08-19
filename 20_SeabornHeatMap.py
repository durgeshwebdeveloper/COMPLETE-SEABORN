import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as pn 
import seaborn as sns





martPiv = mart.pivot_table(index = 'outlet_year', columns = 'outlet-size', values = 'sales')
martPiv 

sns.set_style('white')
plt.figure(figsize = (5,5))

sns.heatmap(martPiv, square = True, annot = True, fmt = '.0f', annot_kws = dict(size = 15,
         weight = 'bold'), linewidths = 0.5, linecolor = 'black', cmap = 'OrRd_r')

sns.heatmap(mart.corr(), vmin = 1, vmax = 1, center = 0, cmap = 'OrRd_r', annot = True, fmt = '.1f', annot_kws = dict(size = 15, weight = 'bold'), linecolor = 'black', linewidths=0.5 )

