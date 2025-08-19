# 1. Import all the required libraries 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

print(pd.set_option('display.max_rows', None))


# 2. Import supermart  data excel file
mart = pd.read_excel("C:/Users/iitia/OneDrive/Documents/COMPLETE SEABORN/supermarket_sales.xlsx")
mart.head()
print(mart)

mart = mart[['Gender', 'Payment', 'Unit price', 'Quantity', 'Total', 'gross income']]
print(mart.head(10))
print(mart)

# 1. Create a basic HISTOGRAM on X OR Y axis
sns.histplot(data = mart, y = 'Total')
plt.show()

# 2. Change the Bins Width using binwidth arguement
sns.histplot(data = mart , x = 'Total', binwidth= 150)
plt.show()

# 3. Change Number of Bins and Interval 
plt.figure(figsize = (15,5))
sns.histplot(data = mart, x = 'Total', bins = np.arrange(0, 1100, 50))
plt.xticks(np.arrange(0,1100, 50))

# 4. Combine with KDE 
sns.histplot(data = mart, x = 'Total', kde = True)
plt.show()

# 5. Use  a categorical variable in HUE and STACK it using MULTIPLE argument 
sns.histplot(data = mart, x = 'Total', hue = 'Payment', multiple= 'stack')
plt.show()

# 6. Make it a step/ poly plot using ELEMENT argument and change the FILL 
sns.histplot(data  = mart, x = 'Total', hue = 'Payment', element = 'poly')
plt.show()

# 7. Use categorical variable and shrink it 
sns.histplot(data = mart,x = 'Total', stat = 'probability')
plt.show()

# 8. Create a Bivariate Histogram 
sns.histplot(data = mart, x  ='Total', y = 'gross income')
plt.show()