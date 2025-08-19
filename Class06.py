# Overview of Plotly and Cufflinks
# Plotly is a powerful, interactive data visualization library that supports a wide range of plot types, 
# including line charts, scatter plots,bar charts, histogams, and more. It offers customization options, interactivity, and integration with other
# libraries like Pandas and NumPy.
# Cufflinks is a Python library that provides a seamless integration between Plotly and Pandas. It allows you to create Plotly figures directly 
# from Pandas DataFrames, simplifying the visualization process.

# How can I create a simple line chart using Plotly?
import plotly.graph_objects as go
x = [1,2,3,4,5]
y = [2,4,5,3,6]

fig = go.Figure(data = [go.Scatter(x = x, y= y)])
fig.show()

# 2. How can I create a bar chart using Cufflinks?
import pandas as pd
import cufflinks as cf 
cf.go_offline()
df = pd.DataFrame({'Category': ['A', 'B','C'], 'Value':[10,20,30]})
df.iplot(kind = 'bar', x = 'Category', y= 'Value')

# 3. How can I customize the appearance of a Plotly Plot?
fig = go.Figure(data = [go.Scatter(x = x, y = y, mode = 'markers', marker_color = 'red', marker_size = 10)])
fig.update_layout(title = 'My Plot', xaxis_title = 'X-axis', yaxis_title = 'y-axis')
fig.show()

# 4. How can I create a 3D scatter plot using Plotly?
import plotly.graph_objects as go 
import numpy as np
x  = np.random.randn(10000)
y = np.random.randn(10000)
z = np.random.randn(1000)

fig = go.Figure(data = [go.Scatter3d(x = x, y = y, z = z)])
fig.show()

# 5. How can I create an interactive plot using Plotly?
fig = go.Figure(data =    [go.Scatter(x  = x, y = y, mode = 'markers', marker_size = 10)])
fig.update_layout(title = 'Interactive Plot')

# Add buttons for zooming and panning 
fig.update_layout(
    updatemenus = [dict(type ='buttons', 
                        buttons = [dict(label = 'Zoom In', method = 'relayout', args = [{'xaxis.rangeslider.visible': True}]),
                        dict(label = 'Zoom Out', method = 'relayout', args = [{'xaxis.rangeslider.visible': False}])
                        ]
                    )
                ]
            )
fig.show()