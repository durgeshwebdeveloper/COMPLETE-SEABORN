# 1. Import all the required libraries 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Import supermart  data excel file
mart = pd.read_excel("C:/Users/iitia/OneDrive/Documents/COMPLETE SEABORN/supermarket_sales.xlsx")
mart.head()
print(mart)

p = sns.catplot(data = mart, x = 'Payment', y = 'Total', col = 'Gender', kind = 'box', row = 'Customer type', palette = 'CMRmap_r', )
plt.show()
p.set_titles(col_template= " {col_name}")