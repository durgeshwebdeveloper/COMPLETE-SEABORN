import pandas as pd 
import seaborn as sns 
import numpy as np 
import matplotlib.pyplot as plt 
mart = pd.read_excel



mart.outlet_size.unique()

mart.outlet_location_type.unique()

learnerea = sns.FacetGrid(mart, col = 'outlet_size')
learnerea.map_dataframe(sns.scatter, x = 'outlet_year', y = 'sales', hue = 'outlet_location_type',
                        marker = '+', alpha = 0.5, color = 'red', s = 100)

learnerea = sns.FacetGrid(mart, col = 'outlet_size', row = 'Outlet_locaiton_type', sharey = 'False', ylim = (0,100))
learnerea.map_dataframe(sns.histplot, x = 'sales')
learnerea.set_axis_labels('sales', 'count')
learnerea.set_titles(col_template='{col_name} Size', row_template= '{row_name} Type')