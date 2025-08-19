# 1. Import all the required libraries 
import pandas as pd
import matplotlib.pyplot as plt 
import  seaborn as sns 

# 2. Import supermart  data excel file
# mart = pd.read_csv(r"C:Users/iitia/OneDrive/Documents/COMPLETE SEABORN/mart_train_sample.csv")
# mart.head()
# print(mart)

# # 3. Create a basic SCATTER PLOT 
# sns.scatterplot(data = mart, x = 'First Name', y = ' Phone 1 - Value')
# print(mart)

# # 4. Grouping basis on a categorical variable using HUE 
# sns.scatterplot(data = mart, x = 'Item_MRP', Y = 'Sales', hue = 'Outlet_Size')

# # 5. Grouping basis on a categorical variable using STYLE and styling Markers as well 
# sns.scatterplot(data = mart, x = 'Item_MRP', y = 'Sales', style = 'Outlet_Size', markers = {"High":"^", "Small": "v", "Medium":"o"})

# # 6. Grouping basis on a categorical variable using HUE & STYLE both together 
# sns.scatterplot(data = mart, x = 'Item_MRP', y= 'Sales', style = 'Outlet_Size', s =200, markers = {"High":"^","Small": "v", "Medium": "o"})

# # 7. Grouping basis on numeric variable using HUE and use PALETTE
# sns.scatterplot(data = mart, x = 'Item_MRP', Y = 'Sales', style = 'Outlet_Size', 
#                 hue= 'Outlet_Size', palette  = 'Purples_r', markers = {"High":"^", "Small": "v","Medium": "o"})

# # 8. Grouping basis on a numeric vaiable usin HUE & SIZE
# sns.scatterplot(data = mart, x = 'Item_MRP', y = 'Sales', hue = 'Outlet_Size', size = 'Tier', sizes =(20, 200), legend ='full',
#                 palette='Purples_r', markers={"High":"^", "Small":"v", "Medium": "o"})

# # 9. Change the Marker size with S arguemnent
# sns.scatterplot(data = mart, x = 'Item_MRP', y= 'Sales', s = 500, color= 'red', edgecolor = 'black')