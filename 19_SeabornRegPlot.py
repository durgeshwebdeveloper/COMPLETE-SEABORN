import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns
tips = sns.load_dataset('tips')
tips.head()

# 1. Create a basic reg plot 
sns.regplot(data = tips, x = 'total_bill', y = 'tip')

# 2. Change the styling of reg plot, only line, only scatter, show/hide the  ci, change the ci value, change n_boot
sns.regplot(data  =  tips, x = 'total_bill',  y = 'tip', color = 'red', marker = '+',
            line_kws = dict(color = 'red', lilnestyle = '--'), scatter_kws = dict(s = 100, color = 'green', alpha = 0.5), ci = 60, n_boot = 500)

# 3. Discuss about the stastical models in seaborn 
sns.regplot(data = tips, x = 'total_bill', y = 'tip')