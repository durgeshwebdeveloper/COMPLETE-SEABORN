# WORKING WITH SEABORN 
# Importing Seaborn, Overview of Seaborn, Distribution Plots

# 1. Importing Seaborn and Basic Plotting 
# How do you import Seaborn in Python script and create a simple scatter plot for the following data. 
# x-values = '[1,2,3,4,5]'
# y-vaues = '[2,3,5,7,11]'
import seaborn as sns 
import matplotlib.pyplot as plt 
x = [1,2,3,4,5]
y = [2,3,5,7,11]
# Creating the scatter plot 
sns.scatterplot(x = x, y = y)
# Adding labels and title
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title("Simple Scatter Plot using Seaborn ")

# Displaying the plot
plt.show()
# Output: In this example, Seaborn is imported as 'sns'  and a simple scatter plot is created using 'sns.scatterplot()'. 

# 2. Overview of Seaborn wiht a Built in Dataset
# Load the buil-in "tips" dataset in Seaborn and display the first five rows.
import seaborn as sns 
#Load the "tips" dataset
tips = sns.load_dataset('tips')

# Displaying the first five rows of the datast.
print(tips.head(5))
# Output: This code uses 'sns.load_dataset('tips')' to load a popular dataset included with Seaborn and then prints the first five rows using 'head()'

# 3. Creating a Distribution Plot 
# Create a distribution plot for the 'total_bill' column in the "tips" dataset. 
import seaborn as sns 
import matplotlib.pyplot as plt 
# Load the "tips" dataset
tips = sns.load_dataset('tips')
# Creating a distribution plot for "total_bill"
sns.histplot(tips['total_bill'], kde = True)
# Adding labels and title
plt.xlabel('Total_Bill')
plt.ylabel('Frequency')
plt.title('Distribution of Total Bill in Tips Datase')
# Displaying the plot 
plt.show()
# Output: In this example. 'sns.histplot()' is used to create a histogram of the "total_bill" column, with a Kernal Dendisty 
# Estimate (KDE) overlay.

# 4. Customizing a Distribution Plot 
# Create a distribution plot for the "total_bill" column in the "tips" dataset with the color set to blue and add a rug plot.
import seaborn as sns 
import matplotlib.pyplot as plt 
# Load the "tips" dataset
tips = sns.load_dataset('tips')
# Creating  a customized distribution plot 
sns.histplot(tips['total_bill'], kde = True, rug = True)
# Adding labels and title 
plt.xlabel('Total Bill')
plt.ylabel('Frequency')
plt.title('Customized Distribution of Total Bill in Tips Dataset')
# Displaying the plot 
plt.show()
# Output: In this example, 'color = 'blue'' set the color of the histogram bars, and 'rug = True' adds a rug plot at 
# the bottom of the graph to show individual data points.

# 5. Creating Multiple Distribution Plot with Facets
# Create a series of distribution plots for the "total_bill", variable, separated by the "sex" variable in the "tips" dataset using 'sns.FacetGrid()'.
import seaborn as sns 
import matplotlib.pyplot as plt 
# Load the "tips" dataset.
tips = sns.load_dataset('tips')

# Creating a FacetGrid for distribution plots
g = sns.FacetGrid(tips, col = 'sex', margin_titles=True)
g.map(sns.histplot, 'total_bill', kde = True)

# Adding labels and titles
g.set_axis_labels('Total_Bill', 'Frequency')
g.set_titles(col_template= 'Sex:{col_name}')
g.fig.suptitle('Distribution of Total Bill by Sex', y = 1.02)
# Displaying the plots 
plt.show()
# Output: In this example, 'sns.FacetGrid()' is used to create separate distribution plots for male female diners,
#     with each plot showing the distribution of "total_bill".