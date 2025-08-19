# 1. Import all the required libraries 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Import supermart  data excel file
mart = pd.read_excel("C:/Users/iitia/OneDrive/Documents/COMPLETE SEABORN/supermarket_sales.xlsx")
# mart.head()
# print(mart)

# 3. Create a basic BOX plot one NUMERIC variable
sns.boxplot(y = 'Total', data = mart, width = 0.2)
plt.show()

# 4. Create a basic BOX plot on one numeric variable by a CATEGORICAL variable 
sns.boxplot(x = 'Payment', y = 'Total', data = mart)
plt.show()

# 5. Create a basic BOX plot on one numeric variable by TWO CATEGORICAL variable using HUE attribute.
sns.boxplot(x ='Payment', y = 'Total', hue = 'Gender', data = mart)
plt.show()

''' SUPPORT NHI KAR RHA HAI AB
# 6. Add MEAN marker in the box plot using Showmeans attribute and change its style using meanprops
sns.boxplot(x = 'Payment', y = 'Total', hue = 'Gender', data = mart, showmeans = True , meanprops = {
    "marker": "o",
    "markerfacecolor": "white",
    "markersize ": "10",
    "markeredgecolor": "black"
})
plt.show()

# 7. Make HORIZONTAL box plot 
sns.boxplot(x = 'Total', y = 'Product line', hue = 'Gender', data = mart, showmeans = True , meanprops = {
    "marker": "o",
    "markerfacecolor": "white",
    "markersize ": "10",
    "markeredgecolor": "black"
})
plt.show()

# 8. Change PALETTE, LINE WIDTH etc...
sns.boxplot(x = 'Payment', y = 'Total', hue = 'Gender', data = mart, showmeans = True , meanprops = {
    "marker": "o",
    "markerfacecolor": "white",
    "markersize ": "10",
    "markeredgecolor": "black", 
} palette= 'CMRamp', linewidth= 5)
plt.show()'''

# 9. Create box plot for EACH OF THE NUMERIC VARIABLE in the dataframe
plt.figure(figsize = (15,5))
sns.boxplot(data = mart)
plt.show()