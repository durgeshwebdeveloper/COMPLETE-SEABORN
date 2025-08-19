# 1. Import all the required libraries 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Import supermart  data excel file
mart = pd.read_excel("C:/Users/iitia/OneDrive/Documents/COMPLETE SEABORN/supermarket_sales.xlsx")
# mart.head()
# print(mart)

# 3. Create a basic VIOLINPLOT
sns.violinplot(y = 'Total', data = mart)
plt.show()

# 4. Create a VIOLINPLOT on two categorical and one numeric variable and use split
sns.violinplot(x = 'payment', y = 'Total', hue  = 'Gender', data = mart, split = True)

# 5. Change the box in the VIOLINPLOT to horizontal lines 
sns.violinplot(x = 'Payment', y = 'Total', hue = 'Gender', data = mart , split = True, inner = 'quartile')

# 6. Draw line for each observations in a VIOLINPLOT 
sns.violinplot(x = 'Payment', y ='Total', hue = 'Gender', data = mart, split = True, inner = 'stick')

# 7. Change the amount of smoothing using "bw" attribute 
sns.violinplot(x = 'Payment', y = 'True', hue= 'Gender' , data = mart, split = True, inner = 'quartile', bw = .2)

# 8. Cut out the extreme values 
sns.violinplot(x = 'Payment', y = 'Total', hue = 'Gender', data = mart, split = True, inner = 'quartile', bw = .2, cut = 0)
