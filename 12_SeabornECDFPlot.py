# 1. Import all the required libraries 
import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt 
import  seaborn as sns 
import statistics as sts


print(pd.set_option('display.max_rows', None))


# 2. Import supermart  data excel file
mart = pd.read_excel("C:/Users/iitia/OneDrive/Documents/COMPLETE SEABORN/supermarket_sales.xlsx")
mart.head()
print(mart)

sns.ecdfplot(data = mart, y = 'gross income', hue = 'Gender', stat='count')
plt.show()