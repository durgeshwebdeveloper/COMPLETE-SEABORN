# 1. Import all the required libraries 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
import statistics as sts 

print(pd.set_option('display.max_rows', None))


# 2. Import supermart  data excel file
mart = pd.read_excel("C:/Users/iitia/OneDrive/Documents/COMPLETE SEABORN/supermarket_sales.xlsx")
mart.head()
print(mart)

mart = mart[['Gender', 'Payment', 'Unit price', 'Quantity', 'Total', 'gross income']]
print(mart.head(10))
print(mart)

# 1. Create a basic KDE plot for Total column 
sns.kdeplot(data = mart , x = 'Total')
plt.show()

# 2. Create KDE for all the numeric variables in dataframe
sns.kdeplot(data = mart)
plt.show()

# 3. Adjust the smoothing using bw_adjust
sns.kdeplot(data = mart, x = 'Total', bw_adjust = 0.5)
plt.show()

# 4. Group the KDE on a category variable 
sns.kdeplot(data = mart, x = 'Total', hue = 'Payment')
plt.show()

# 5. Stack KDE on a category using MULTIPLE arguement 
sns.kdeplot(data = mart, x = 'Total', hue = 'Payment', multiple= 'stack')
plt.show()

# 6. Use log scalling to map the variable in KDE 
sns.kdeplot(data = mart, x = 'Total', log_scale= True) 
plt.show()

# # 7. Change styling of hued KDE using linewidth, palette, alpha ,etc..
sns.kdeplot(data = mart, x = 'Total', hue = 'Payment', multiple= 'stack' , linewidth = 5, palette= 'Dark2', alpha = 0.5)
plt.show()

# 8. Create  a bivariate KDE 
sns.kdeplot(data = mart, x = 'Unit price', y = 'gross income')
plt.show()

# 9. Group the bivariate KDE on a categorical variable and show the contours 
sns.kdeplot(data = mart, x = 'Unit price', y = 'gross income', hue  = 'Gender', fill = True, levels = 5, thresh = 0.2)
plt.show()