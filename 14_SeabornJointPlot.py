# 1. Import all the required libraries 
import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt 
import  seaborn as sns 
import statistics as sts


print(pd.set_option('display.max_rows', None))

iris = sns.load_dataset('iris')
iris.head()


# # 2. Drawing a first basic JOINT plot 
sns.jointplot(data = iris,  x = 'sepal_length', y = 'petal_length')
plt.show()

 # 3. Change it's kind to  "Scatter" | "kde"| "hist"| "reg"| "resid"
sns.jointplot(data = iris, x = 'sepal_length', y = 'petal_length', kind = 'resid')
plt.show()

# # 4. Grouping based on a categorical variable 
sns.jointplot(data = iris, x = 'sepal_length', y = 'petal_length', hue = 'species')
plt.show()

# 5. Formatting  All and Individual Plots 
sns.jointplot(data = iris, x = 'sepal_length', y = 'petal_length',
            #   color = 'red',
                # hue = 'species',
            #    palette='BuPu',
             joint_kws  = dict(marker = '+', color = 'red'), marginal_kws = dict(color = 'green', kde = True))
plt.show()

# 6. Adjust height , rati, space and show / hide the marginal_thicks
sns.jointplot(data = iris, x = 'sepal_length', y = 'petal_length', height = 5, ratio = 3, space = 5, marginal_ticks=True)
plt.show()

# # 7. Plot KDE and RUG on top of Joint plot 
l = sns.jointplot(data = iris, x = 'sepal_length', y = 'petal_length', joint_kws = dict(color = 'red'))
l.plot_joint(sns.kdeplot)
l.plot_joint(sns.rugplot, height = 0.1, color = 'red')
plt.show()