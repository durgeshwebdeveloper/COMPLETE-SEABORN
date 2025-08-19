# 1. Import all the required libraries 
import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt 
import  seaborn as sns 
import statistics as sts

print(pd.set_option('display.max_rows', None))

iris = sns.load_dataset('iris')
iris = iris[['species', 'sepal_length', 'petal_length']]
iris.head()

#2. Creating a  basic PAIR Plot 
sns.pairplot(data = iris)
plt.show()

# 3. Changing the diagonal plot KIND to KDE, HIST or None 
sns.pairplot(data = iris, diag_kind = 'kde')
plt.show()

# 4. Changing the non-diagonal plot KIND to scatter , KDE, HIST or REG 
sns.pairplot(data = iris, kind = "reg")
plt.show()

# 5. Adding hue to the PAIR PLOT 
sns.pairplot(data = iris, hue = 'species')
plt.show()

# 6. Creating PAIR PLOT for specific list of variables (diag_kind  = None)
sns.pairplot(data = iris, corner=True)
            #   x_vars = ['sepal_width', 'petal_width','petal_length'],
            #  y_vars = ['sepal_length', 'sepal_width'], diag_kind = None)
plt.show()

# 7. Showing only the lower triagle using CORNER arguement 
sns.pairplot(data = iris, corner = True)
plt.show()

# 8. Making changes specific to Diagonal and Non-Diagonal plots separately
sns.pairplot(data = iris
             , diag_kws = dict(color = 'green', kde = True)
              , plot_kws = dict(color = 'red', marker = 10, s = 100))
plt.show()

# 9. Creating KDE plot on top of the PAIR PLOT using map_lower or upper
l = sns.pairplot(data = iris, plot_kws = dict(color = 'red'))
l.map_upper(sns.kdeplot)
l.map_lower(sns.kdeplot)
plt.show()
