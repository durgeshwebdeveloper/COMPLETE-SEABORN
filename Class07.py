# Working With Plotly and Cufflinks 
# Using Cufflinks and iplot() - scatter, bar, box, spread, ratio

# Using Cufflinks and iplot() in Plotly()
# Cufflinks provides a seamless integration between Pandas DataFrames and Plotly , making it easier to create visualization. The iplot()
# method allows you to directly create Plotly figures from Panas DataFrames.

# 1. How can I create a scatter plot using Cufflinks andiplot()?
import pandas as pd
import cufflinks as cf
cf.go_offline()
df = pd.DataFrame({'x':[1,2,3,4,45], 'y': [2,4,5,3,6]})
df.iplot(kind = 'scatter', x ='x', y = 'y', title = 'Scatter Plot')

# 2. How can I create a bar chart Cufflinks and iplot()?
import pandas as pd 
import cufflinks as cf
import numpy as np

df = pd.DataFrame({'Category': ['A', 'B', 'C'], 'Value':[10, 20, 30]})
df.iplot(kind = 'bar', x = 'Category', y = 'Value', title = 'Bar Chart')

# 3. How can I create a box plot using Cufflinks and iplot()?
import pandas as pd 
import cufflinks as cf 

df = pd.DataFrame({'Category':['A', 'B', 'C'], 'Value':np.round.randn(100)})
df.iplot(kind = 'box', x = 'Category', y = 'Value', title =  'Box Plot')

# 4. How can I create a spread plot using Cufflinks and iplot()?
import pandas as pd 
import cufflinks as cf 

df.iplot(kind = 'spread', x = 'Category', y = 'Value', title = 'Spread Plot')

# 5. How can I create a ratio plot using Cufflinks and iplot()?
import pandas as pd 
import cufflinks as cf 

df = pd.DataFrame({'Categor':['A', 'B', 'C'], 'Value1':[10, 20, 30], 'Value2':[5, 15, 25]})
df.iplot(kind = 'ratio', x = 'Category', y = 'Value1', y2 = 'Value2', title = 'Ratio Plot')
