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

# 3. Create a basic RUG plot for one variable
plt.figure(figsize = (15,5))
sns.rugplot(data = mart, x = 'Unit price')
plt.show()

# 4. Create a RUG plot for two variables
plt.figure(figsize = (15,5))
sns.rugplot(data = mart, x = 'Unit price', y = 'gross income')
plt.show()

# 5. Group it by a categorical variable using hue
plt.figure(figsize = (15,5))
sns.rugplot(data = mart, x = 'Unit price', y = 'gross income', hue  = 'Gender')
plt.show()

# 6. Change the height of Rugs in the RUG Plot 
plt.figure(figsize  = (15,5))
sns.rugplot(data = mart, x = 'Unit price', y = 'gross income', hue = 'Gender', height = 0.05)
plt.show()

# 7. Combine this with a KDE plot 
plt.figure(figsize = (15,5))
sns.kdeplot(data = mart, x = 'Unit price', y = 'gross income', hue = 'Gender', fill = True)
sns.rugplot(data = mart, x = 'Unit price', y = 'gross income', hue = 'Gender')
plt.show()

# 8.Combine this with a SCATTER PLOT 
plt.figure(figsize = (15,5))
sns.scatterplot(data = mart, x  ='Unit price', y = 'gross income', hue = 'Gender')
sns.rugplot(data = mart, x = 'Unit price', y  = 'gross income', hue = 'Gender')
plt.show()

# 9.Show the Rugs outside of the Axis
plt.figure(figsize  = (15,5))
sns.kdeplot(data = mart, x = 'Unit price', y = 'gross income', hue = 'Gender', fill = True)
sns.rugplot(data = mart, x = 'Unit price', y = 'gross income', hue = 'Gender', height = 0.01, clip_on = False)
plt.show()