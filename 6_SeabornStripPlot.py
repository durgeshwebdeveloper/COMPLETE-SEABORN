# 1. Import all the required libraries 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Import supermart  data excel file
mart = pd.read_excel("C:/Users/iitia/OneDrive/Documents/COMPLETE SEABORN/supermarket_sales.xlsx")
mart.head()
print(mart)

# 3. Create a basic STRIP PLOT 
sns.stripplot(data = mart, y = "Total")
plt.show()

# 4. Expand markers in STRIP PLOT using  jitter
sns.stripplot(data = mart, y = 'Total', jitter = 0.2)
plt.show()

# 5. Draw line around the points using LINEWIDTH
sns.stripplot(data = mart, y = 'Total', linewidth = 0.2)
plt.show()

# 6. Include third categorical variable with HUE 
sns.stripplot(data = mart, y = 'Total', x = "Payment", hue = "Gender", jitter = 0.2, linewidth = 0.5)
plt.show()

# 7. Separate each level of  hue using DODGE
sns.stripplot(data = mart, y = 'Total', x = 'Payment', hue = "Gender", jitter = 0.2, linewidth = 0.5, dodge = True ) 
plt.show()

# 8. Draw the strips on top of VIOLIN PLOT
sns.stripplot(data = mart, y = 'Total', x = 'Payment', jitter = 0.1)
sns.violinplot(data = mart, y = 'Total', x = 'Payment', color = 'gray')
plt.show()

# 9. Draw the strips on top of BOX PLOT 
sns.stripplot(data = mart, y = 'Total', x = 'Payment', color = 'black')
sns.boxplot(data = mart, y = 'Total', x  = 'Payment', color = "gray")
plt.show()