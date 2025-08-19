# 1. Installing Seaborn 
# pip install seaborn

# 2. Importing all the required libraries 
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns

# 3. Import the data 
mart = pd.read_excel("C:/Users/iitia/OneDrive/Documents/COMPLETE SEABORN/supermarket_sales.xlsx")
mart.head()
# print(mart)

# 4. Creating a COUNTPLOT
sns.countplot(x = 'Gender', data = mart)