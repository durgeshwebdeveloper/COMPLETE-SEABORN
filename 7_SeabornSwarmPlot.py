# 1. Import all the required libraries 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Import supermart  data excel file
mart = pd.read_excel("C:/Users/iitia/OneDrive/Documents/COMPLETE SEABORN/supermarket_sales.xlsx")
mart.head()
print(mart)

# 3. Create a basic SWARM PLOT  on Tota column
sns.swarmplot(data = mart, y = 'Total')
plt.show()

# 4. Create SWARM PLOT group CATEGORIES 
sns.swarmplot(data = mart, y = 'Total', x = 'Payment', hue =  'Gender')
plt.show()

# 5. Showing Hues separately on the categorical axis 
plt.figure(figsize = (15, 5))
sns.swarmplot(data  = mart, y = 'Total', x = 'Payment', hue  = 'Gender', split = True)
plt.show()

# 6. Styling a SWARM - Change the marker , size, color, edge color...
plt.figure(figsize = (15,5))
sns.swarmplot(data = mart, y = 'Total', x  = 'Payment', size= 10, color = 'green', edgecolor='black')
plt.show()
 
# 7. Overlay a SWARM PLOT on a BOX PLOT 
sns.boxplot(data = mart , y = 'Total',  x = 'Payment')
sns.swarmplot(data= mart, y = 'Total', x  = 'Payment', color = 'black')
plt.show()

# 8. Overlay a SWARM PLOT on a VIOLIN PLOT 
sns.violinplot(data = mart,  y = 'Total', x = 'Payment', inner = None, width = 1)
sns.swarmplot(data = mart, y = 'Total', x = 'Payment', color = 'white')
plt.show()