# Working with Plotly and  Cufflinks

# 1. Installing Importing Plotly and Cufflinks
# Overview of Plotly and Cufflinks

# Installing Plotly 
# How can you install Plotly using pip in you Python Environment?
# => To install Plotly, open your terminal or command prompt and run the following command.
# pip install plotly
# => This command installs the latest version of Plotly. You can confirm the Installation by checking the version.

# import plotly 
# print(plotly.__version__)   # This should print the installed version number.

# 2. Installing Cufflinks 
# What is the command to install Cufflinks, and how do you verify its installation ?
# => To install Cufflinks, you can use the following command.
# pip install cufflinks

# => To verify that Cufflinks has been installed correctly, run the following in your Python environment:
# import cufflinks as cf 
# print(cf.__version__)  # This should print the installed version numbers

# 3. Import Plotly 
# How do you import the necessary libraries from Plotly for creating a basic scatter plot?
# => To create a basic scatter plot with Plotly, you can import the required libraries as follows:
import plotly.express as px
import plotly.graph_objects as go 

# => You can then create a scatter plot using 'plotly.express' like this:
# Sample Data
# df = px.data.iris()

# Creating a scatter plot 
# fig  = px.scatter(df , x = 'sepal_width', y = 'sepal_length', color = 'species')
# fig.show()

# 4. Importing Cufflinks
# How do you import Cufflinks and set it to work with Plotly?
# You can import Cufflinks and set it up to work with Plotly as follows:
import cufflinks as cf 
import pandas as pd

# Set Cufflinks to work with Plotly
cf.go_offline()   # Use this to set Cufflinks to offline mode 

# You can then create a plot using Cufflinks like this: 
# Sample Data 
df = pd.DataFrame({ 'x':[1,2,3,4,5],'y':[10, 11, 12, 13, 14]})

# Creating  a line plot 
df.iplot(x = 'x', y = 'y', kind = 'line', title = 'Simple Line Plot')

# 5. Combining Plotly and Cufflinks 
# How can you create a combined plot uisng both Plotly and Cufflinks?
# You can you create combined plot using both libraries as follows:
import plotly.express as px
import cufflinks as cf 
import pandas as pd

# Set Cufflinks to work with Plotly
cf.go_offlne()

# Sample Data 
df = pd.DataFrame({'x':[1,2,3,4,5,], 'y':[10,15,13,17,20], 'category':['A','B','A','B','A']})

# Creating a scatter plot with Plotly
fig = px.scatter(df, x = 'x', y = 'y', color = 'category', title = 'Scatter Plot with Plotly')
fig.show()

# Creating a bar plot with Cufflinks
df.iplot(x = 'x',y = 'y', title = 'Bar Plot with Cufflinks')

