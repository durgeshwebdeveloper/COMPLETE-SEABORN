# 1. Importing all the required libraries 
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns

# 2. Import supermart  data excel file
mart = pd.read_excel("C:/Users/iitia/OneDrive/Documents/COMPLETE SEABORN/supermarket_sales.xlsx")
mart.head()
print(mart)

# 3. Create a basic COUNTPLOT to get number of transcation for each of the product line and change the figure size.
plt.figure(figsize = (15,5))
sns.countplot(x = "Product line", data = mart)
plt.show()

# 4. Make it horizontal bar plot 
sns.countplot(y = "Product line", data = mart)
plt.show()

# 5. Add hue to get the count on two categories i.e. Product line and Gender 
plt.figure(figsize = (15,5))
sns.countplot(x = "Product line", hue = "Gender", data = mart)
plt.show()

# 6. Using different color palette
plt.figure(figsize = (15,5))
sns.countplot(x = "Product line", hue = "Gender", data = mart , palette ='PuBuGn_r')
plt.show()

# 7. Change Styles using facecolo, linewidth and edge color 
plt.figure(figsize = (15,5))
sns.countplot(x =  "Product line", data = mart, facecolor = (0,0,0,0), linewidth = 5, edgecolor = sns.color_palette('dark', 3))
plt.show()