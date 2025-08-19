# Working with Seaborn Contd.
# Categorical Data Plots 
# => factorplot, boxplot, violinplot, stripplot, swarmplot, barplot, countplot

# 1.Creating a Box Plot 
# Create a box plot to show the distribution of the "total_bill" variable in the "tips" dataset, group by the "day" variable.
# import seaborn as sns
# import matplotlib.pyplot as plt 

# # Load the "tips" dataset 
# tips= sns.load_dataset('tips')

# # Creating a box plot 
# sns.boxplot(x = 'day', y = 'total_bill', data = tips)

# # Adding labels and title
# plt.xlabel('Day of the week')
# plt.ylabel('Total Bill')
# plt.title('Box Plot of Total Bill by Day')

# # Displying the plot 
# plt.show()
# Output: In this example, the 'sns.boxplot()' function is used to visualize  the distribution of "total_bill" for different days of the week. 

# 2. Creating a Violin Plot 
# Create a violin plot for the "total_bill" variable in the "tips" dataset, grouped by the "time" variable (lunch or dinner)
import seaborn as sns 
import matplotlib.pyplot as plt 

# Load the "tips" dataset 
# tips = sns.load_dataset('tips')

# # Creating a violin plot 
# sns.violinplot(x = 'time', y = 'total_bill', data = tips)

# # Adding labels and title
# plt.xlabel('Time(Lunch/Dinner)')
# plt.ylabel("Total Bill")
# plt.title('Violin Plot of Total Bill by Time')

# #Displaying the plot 
# plt.show()
# Output: This code snipet creates a violin plot to visualize the distribution of "total_bill" for 
# lunch dinner times using 'sns.violinplot()'. 

# 3. Creating a Bar Plot
# Create a bar plot to show the average total bill for each day in the "tips" dataset. 
# import seaborn as sns
# import matplotlib.pyplot as plt

# # Load the "tips" dataset
# tips = sns.load_dataset('tips')

# # Creating a bar plot 
# sns.barplot(x = 'day', y = 'total_bill', data = tips, estimator=sum)

# # Adding labels and title 
# plt.xlabel('Day of the Week')
# plt.ylabel('Total Bill (Sum)')
# plt.title('Totla Bill by Day of the Week')

# # Displaying the plot 
# plt.show()
# Output: In this exsmple, the 'sns.barplot()' funciton is used to show the total bill for each day of the week by using the sum as the estimator. 

# 4. Creating a Count Plot 
# Create a countplot to show the number of diners (counts) for each "sex" in the "tips" dataset. 
import seaborn as sns 
import matplotlib.pyplot as plt 

# Load the "tips" dataset 
# tips = sns.load_dataset('tips')

# # Creating  a count plot 
# sns.countplot(x = 'sex', data = tips)

# # Adding labels and title 
# plt.xlabel('Sex')
# plt.ylabel('Count')
# plt.title('Count of Diners by Sex')

# # Displaying the plot 
# plt.show()
# Output: This code generates a count plot using 'sns.countplto()' to visulaize how many male and female diners there are in the dataset.

# 5. Creating a Swarm Plot 
# Creating a swarm plot to visulize the distribution of "total_bill" grouped by "day" in the "tips" dataset.
import seaborn as sns 
import matplotlib.pyplot as plt 

# Load the "tips" dataset 
tips = sns.load_dataset('tips')

# Creating a swarm plot 
sns.swarmplot(x = 'day', y = 'total_bill', data = tips)

# Adding labels and title 
plt.xlabel('Day of the Week')
plt.ylabel('Total Bill')
plt.title('Swarm Plot of Total Bill by Day')

# Displaying the plot 
plt.show()
