import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np 
import seaborn as sns

# from sunbird.categorical_encoding import frequency_encoding

pd.set_option('display.max_rows', None)

mart = pd.read_excel



martPiv = mart.pivot_table(index = 'outlet_year',columns = 'outlet_size',values = 'sales')
martPiv.head()

sns.clustermap(martPiv, col_cluster=False, annot = True, fmt =  '.0f', z_score = 1, standard_scale = 1, linewidth = .5)