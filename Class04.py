#   Working with Seaborn Contd.
# Grid and PairGrid, Regression Plots, Seaborn Settings - Style and Color

# 1. Creating a Grid Plot 
# Create a grid plot using 'sns.FaceGrid' to show the total bill by day, with separate plots for each time (lunch and dinner) in the "tips" dataset. 
import seaborn as sns
import matplotlib.pyplot as plt 

# Load the "tips" dataset
tips = sns.load_dataset('tips')

# Creating a FaceGrid
g = sns.FacetGrid(tips, col = 'time', margin_titles=True)
g.map(sns.scatterplot, 'day', 'total_bill')

# Adding labels and title
g.set_axis_labels('Day of the Week', 'Total Bill')
g.set_titles(col_template='Time: {col_name}')
g.fig.suptitle('Total Bill by Day and Time', y = 1.02)

# Displaying the plot 
plt.show()
# Output: This code uses 'sns.FaceGrid' to create a grid of scatter plots, showing the relationship between the day of the week and total bill,
# separated by lunch and dinner

# # 2. Creating  a PairGrid
# Use 'sns.PairGrid' to visualize the relationship between the numerical features in the "tips" dataset, colored by the "sex" variable.
import seaborn as sns
import matplotlib.pyplot as plt 

# Load the "tips" dataset
tips  = sns.load_dataset('tips')

# Creating a PairGrid
g = sns.PairGrid(tips, hue = 'sex')
g.map_lower(sns.scatterplot)
g.map_diag(sns.histplot)
g.add_legend()

# Displaying the plot 
plt.suptitle('PairGrid of Tips Dataset', y = 1.02)
plt.show()
# Output: In this example, a 'PairGrid' is created to visualize the pairwise relationships between numerical features with scatter plots for lower
# triangles and histograms for the diagonal. 

# 3. Creating a Regreesion Plot 
# Create  a regression to show the relatonship between "total_bill" and "tip" in the "tips" dataset
# import seaborn as sns 
# import matplotlib.pyplot as plt 

# Load the "tips" dataset 
tips = sns.load_dataset('tips')

# Creating a regression plot 
sns.regplot(x = 'total_bill', y = 'tip', data = tips)

# Adding labels and title
plt.xlabel('Total Bill')
plt.ylabel('Tip')
plt.title('Regreesion Plot of Total Bill vs Tip')

# Displaying the plot
plt.show()
# Output: This code snippet uses 'sns.replot()' to create a scatter plot with a linear, illustrating the relationship between total bill and tip amounts. 

# 4. Customizing Styles in Seaborn 
# Change the Seaborn style to "darkgrid" and create a simple line plot for the "total_bill" over the days of the week in the "tips" dataset. 
import seaborn as sns
import matplotlib.pyplot as plt

# Load the "tips" dataset
tips = sns.load_dataset('tips')

# Set the style to 'darkgrid'
sns.set_style('darkgrid')

# Creating a line plot for total bill over days 
sns.lineplot(x = 'day', y = 'total_bill', data = 'tips', estimator = 'mean')

# Adding labels and title
plt.xlabel('Day of the Week')
plt.ylabel('Average Total Bill')
plt.title('Average Total Bill by Day with Darkgrid Style')

# Displaying the plot 
plt.show()

# 5. Customizing Color Paletes 
# Create a count plot of the "day" variable in the "tips" dataset using  a custom color palette.
import seaborn as sns
import matplotlib.pyplot as plt 

# Load the "tips" dataset
tips = sns.load_dataset('tips')

# Set a custom color palettes
sns.set_palette('pastel')

# Creating  a count plot 
sns.countplot(x = 'day', data = tips)

# Adding a labels and title
plt.xlabel('Day of the Week')
plt.ylabel('Count of Diners')
plt.title('Count of Diners by Day with Custom Color Palette')

# Displaying the plot 
plt.show()
# # Output: In this example, a custom pastel color palette is applied to a count plot created with 'sns.countplot()'. 
