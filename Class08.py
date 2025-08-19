# Working with Plotly and Cufflinks Contd. 
# heatmap, surface, histogram, bubble

# Using Cufflinks and Plotly for Heatmaps, Surface Plots, Histograms, and Bubble Plots Cufflinks provides a seamless integration between 
# Pandas DataFrames and plotly, making it easier to create visualizations.

# Example Questoins and Solutions
# 1. How can I create a Heatmap using Cufflinks and Plotly?
import pandas as pd
import cufflinks as cf 

cf.go_offline()
# Sample Data 
df = pd.DataFrame({'A':[1,2,3], 'B':[4,5,6], 'C': [7,8,9]})

# Create a heatmap
df.iplot(kind = 'heatmap', title = 'Heatmap')

# 2. How can I create a Surface Plot using Cufflinks and Plotly?
import pandas as pd
import cufflinks as cf 
import numpy as np 

# Create  3D data 
x, y, z = np.random.rand(2, 100)

# Create a Surface Plot 
df = pd.DataFrame({'x': x, 'y':y, 'z':z})
df.iplot(kind = 'surface', x= 'x', y = 'y', z = 'z', title = 'Surface Plot')

# 3. How can I create a histogram using Cufflinks and Plotly?
import pandas as pd 
import cufflinks as cf 
df = pd.DataFrame({'data':np.random.randn(1000)})

# Create a Histogram 
df.iplot(kind = 'histogram',x = 'data')

# 4. How can I Create a bubble plot using Cufflinks and Plotly?
import pandas as pd 
import cufflinks as cf 
df = pd.DataFrame({'x':[1,2,3,4,5], 'y':[2,4,5,3,6], 'size':[10, 20, 30, 40, 50]})

# Create a bubble plot 
df.iplot(kind = 'bubble', x = 'x', y = 'y', size = 'size', title = 'Bubble Plot')

# 5. How can I customize the appearance of a Plotly Chart created using Cufflinks?
import pandas as pd
import cufflinks as cf 
df.iplot(kind = 'scatter', x= 'x', y = 'y', title = 'Scatter Plot', color = 'red', symbol = 'x', size = 10)