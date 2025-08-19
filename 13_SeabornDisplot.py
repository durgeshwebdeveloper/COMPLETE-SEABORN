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

mart = mart[['Gender', 'Payment', 'Unit price', 'Quantity', 'Total', 'gross income' , 'Branch']]
print(mart.head(10))
print(mart)


sns.displot(data = mart, y = 'Total', kde = True, rug = True, rug_kws = {'height':0.05},
             hue = 'Payment' , multiple = 'stack', col = 'Branch', row = 'Gender')
plt.show()