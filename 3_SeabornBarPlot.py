# 1. Import all the required libraries
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns
import numpy as np 

# 2. Display the SEABORN dataset names and load one of them for example.
# sns.get_dataset_names()
# titanic = sns.load_dataset('titanic')
# titanic.head()

# 3. Import supermart  data excel file
mart = pd.read_excel("C:/Users/iitia/OneDrive/Documents/COMPLETE SEABORN/supermarket_sales.xlsx")
mart.head()
print(mart)

# 4. Create a basic BARPLOT.
plt.figure(figsize = (15,5))
sns.barplot(x = 'Product line', y = 'Total', data = mart )
plt.show()

# 5. Add HUE to the barplot.
plt.figure(figsize = (15,5))
sns.barplot(x = 'Product line', y = 'Total', hue = 'Gender', data = mart)
plt.show()

# 6. Make the barplot HORIZOTNAL
plt.figure(figsize = (15,5))
sns.barplot(x = 'Total', y = 'Product line', data  = mart)
plt.show()

# 7. Plot the bars in a given ORDER
plt.figure(figsize = (15,5))
sns.barplot(x  = 'Product line', y  = 'Total', hue = 'Gender', data  = mart , order = ['Electronic _accessories', 'Fashion_accessories', 
'Food_and_beverages', 'Health_and_beauty', 'Home_and_beauty','Home_and_lifestyle', 'Sports_and_travel'], hue_order = ['Male', 'Female'])
plt.show()

x = mart['Product line'].sort_values()
x.unique()
plt.show()

# 8. Add cap on the ERROR BAR
plt.figure(figsize = (15,5))
sns.barplot(x  = 'Product line', y  = 'Total', hue = 'Gender', data  = mart , order = ['Electronic _accessories', 'Fashion_accessories', 
'Food_and_beverages', 'Health_and_beauty', 'Home_and_beauty','Home_and_lifestyle', 'Sports_and_travel'], hue_order = ['Male', 'Female'], capsize = 0.2)
plt.show()

# 9. Remove the error bar using ci(cumulative frequency)
plt.figure(figsize = (15,5))
sns.barplot(x  = 'Product line', y  = 'Total', hue = 'Gender', data  = mart , order = ['Electronic _accessories', 'Fashion_accessories', 
'Food_and_beverages', 'Health_and_beauty', 'Home_and_beauty','Home_and_lifestyle', 'Sports_and_travel'], hue_order = ['Male', 'Female'], ci = None)
plt.show()

# 10. Change bar colors using COLOR attribute 
plt.figure(figsize = (15, 5))
sns.barplot(x  = 'Product line', y  = 'Total', hue = 'Gender', data  = mart , order = ['Electronic _accessories', 'Fashion_accessories', 
'Food_and_beverages', 'Health_and_beauty', 'Home_and_beauty','Home_and_lifestyle', 'Sports_and_travel'], hue_order = ['Male', 'Female'], color = 'red')
plt.show()

# 11. Change the color using PALLETE attribute.
plt.figure(figsize = (15,5))
sns.barplot(x  = 'Product line', y  = 'Total', hue = 'Gender', data  = mart , order = ['Electronic _accessories', 'Fashion_accessories', 
'Food_and_beverages', 'Health_and_beauty', 'Home_and_beauty','Home_and_lifestyle', 'Sports_and_travel'], palette = 'cividis')
plt.show()

# 12. Using SATURATION parameter 
plt.figure(figsize = (15,5))
sns.barplot(x  = 'Product line', y  = 'Total', hue = 'Gender', data  = mart , order = ['Electronic _accessories', 'Fashion_accessories', 
'Food_and_beverages', 'Health_and_beauty', 'Home_and_beauty','Home_and_lifestyle', 'Sports_and_travel'], palette = 'cividis', saturation= 0.1)
plt.show()

# 13. Change the default aggregation method using estimator parameter.
plt.figure(figsize = (15,5))
sns.barplot(x  = 'Product line', y  = 'Total', hue = 'Gender', data  = mart , order = ['Electronic _accessories', 'Fashion_accessories', 
'Food_and_beverages', 'Health_and_beauty', 'Home_and_beauty','Home_and_lifestyle', 'Sports_and_travel'], palette= 'cividis', estimator = np.median)
plt.show()