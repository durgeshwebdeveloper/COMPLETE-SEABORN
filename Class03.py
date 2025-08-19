# Here are five examples questions on "Matrix Plots" in Seaborn, including  solutions for each: 

# 1. Creating  a Heatmap 
# Create  a heatmap to visualize the correlation matrix of the  "tips" dataset.
import seaborn as sns 
import matplotlib.pyplot as plt 

# Load the "tips" dataset.
tips = sns.load_dataset('tips')

# Calculate the correlation matrix.
correlation_matrix =  tips.corr()

# Creating a heatmap
sns.heatmap(correlation_matrix, annot = True, cmap = 'coolwarm', fmt = ".2f")

# Adding title 
plt.title('Correlation Heatmap of Tips Dataset')

# Displaying the plot 
plt.show()
# Output: In this example, a heatmap is created to visualize between numerical features in the "tips" dataset, with annotations for clarity.

# 2. Creating  a Pair Plot 
# Create a pair plot for the "tips" dataset, showing the relationships between numerical features and color the points by the "sex" variable. 
import seaborn as sns
import matplotlib.pyplot as plt 

# Load the "tips" dataset 
tips = sns.load_dataset('tips')

# Creating a pair plot 
sns.pairplot(tips, hue = 'sex')

# Adding title 
plt.title('Pair Plot of Tips Dataset')

# Displaying the plot 
plt.show()
# Output: This code generates a pair plot that visulaizes pairwaise relationships in the "tips" dataset.

# 3. Creating a Cluster Map 
# Create a cluster map of the "tips" dataset based on the correlation matrix.
import seaborn as sns
import matplotlib.pyplot as plt

# Load the "tips" dataset
tips = sns.load_dataset('tips')

# Calculate a cluster map 
correlation_matrix = tips.corr()

# Creating a cluster map 
sns.clustermap(correlation_matrix, annot = True, cmap = 'coolwarm', gmt = ".2f")

# Adding title 
plt.title("Cluster Map of this Dataset Correlations")

# Displaying the plot 
plt.show()

# 4. Creating  Heatmap with Custom Annotations. 
# Creating  a heatmap of the "total_bill" grouped by "day" and "time " in the "tips" dataset, with custom annotations for the values.
import seaborn as sns 
import matplotlib.pyplot as plt
import pandas as pd

# Load the 'tips' dataset
tips = sns.load_dataset('tips')

# Pivoting the dataset to create a matrix 
pivot_table  = tips.pivot_table(values= 'total_bill', index = 'day', columns='time', aggfunc = 'mean')

# Creating a heatmap with custom annotations
sns.heatmap(pivot_table, annot=True, fmt = '.2f', cmap= 'YiGnbu')

# Adding labels and title 
plt.xlabel('Time (Lunch/Dinner)')
plt.ylabel('Day of the Week')
plt.title('Heatmap of Average Total Bill by Day and Time')

# Displying the plot 
plt.show()

# 5. Visualizing  a Confusion Matrix 
# Using a confusion matrix, visualize the performance of a classification model using synthetic data.
# import seaborn as sns
# import matplotlib.pyplot as plt 
# from sklearn.metrics import confusion_matrix

# # Synthetic true labels and predictions 
# true_labels = [1,0,1,1,0,0,1,0,1,0]
# predictions = [1,0,1,0,0,0,1,1,0,0]

# # Calculate confusion matrix 
# cm = confusion_matrix(true_labels, predictions)

# Creating  a heatmap for the confusion matrix
# sns.heatmap(cm,annot = True, fmt = 'd', cmap = 'Blues', xticklabels=['Predicted 0', 'Predicted 1'], yticklabels=['Actual 0', 'Actual 1 '])

# # Adding labels and title 
# plt.xlabel('Predicted Labels')
# plt.ylabel('True Labels')
# plt.title('Confusion Matrix Heatmap')

# # Displaying the plot 
# plt.show()

