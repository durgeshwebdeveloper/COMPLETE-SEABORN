import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns







sns.relplot(data = mart, x = "Outlet_Year", y = "Sales", s = 100, hue = 'Outlet_Size', 
            col = 'Outlet_Size', row = 'tier', hue = 'Outlet_Size',palette= ['green', 'red', 'yellow'])