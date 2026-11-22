from turtle import lt

import matplotlib.pyplot as plt

import random

#create a simple line plot
# x = [1, 2, 3, 4, 5]
# y = [2, 4, 6, 8, 10]
# plt.plot(x, y)
# plt.show()


#customizing the plot
# x = [1, 2, 3, 4, 5]
# y = [2, 4, 6, 8, 10]
# plt.plot(x, y, color='red', linestyle='--', marker='o', label='Line 1',linewidth=2, markersize=8)
# plt.title('Simple Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()
# plt.figure(figsize=(4, 2))  #---->>specify the size of the figure


#multiple lines and legends 
# x = [1, 2, 3, 4, 5]
# y1 = [2, 4, 6, 8, 10]
# y2 = [1, 3, 5, 7, 9]
# plt.plot(x,y1, label='Line 1', color='blue', linewidth=2)
# plt.plot(x,y2, label='Line 2', color='green', linewidth=2)
# plt.title('Multiple Lines Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.legend()
# plt.show()


#bar chart
# x = [1, 2, 3, 4, 5]
# y = [2, 4, 6, 8, 10]
# plt.bar(x, y)
# plt.title('Simple Bar Chart')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

#Histogram --used for disreibution of data anlysis
# data = [random.randint(1, 100) for _ in range(1000)]
# plt.hist(data, bins=5, color='skyblue', edgecolor='black')
# plt.title('Histogram')
# plt.show()

#pie chart
# labels = ['A', 'B', 'C', 'D']
# sizes = [25, 30, 20, 25]
# plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
# plt.title('Pie Chart')
# plt.show()

#scatter plot --find the relationship between two variables
# x = [random.randint(1, 100) for _ in range(100)]
# y = [random.randint(1, 100) for _ in range(100)]
# plt.scatter(x, y, color='purple', alpha=0.5)
# plt.title('Scatter Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

#subplots --used to create multiple plots in a single figure
# x = [1, 2, 3, 4, 5]
# y1 = [2, 4, 6, 8, 10]
# y2 = [1, 3, 5, 7, 9]

# plt.subplot(2, 1, 1)  # 2 rows, 1 column, 1st subplot
# plt.plot(x, y1, label='Line 1', color='blue', linewidth=2)
# plt.title('Subplot 1')

# plt.subplot(2, 1, 2)  # 2 rows, 1 column, 2nd subplot
# plt.bar(x, y2, label='Line 2', color='green', linewidth=2)
# plt.title('Subplot 2')

# plt.tight_layout()  # Adjusts the spacing between subplots
# plt.show() 


#matplotlib with pandas - real data
import pandas as pd

data= {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],

    'Salary': [50000, 60000, 70000, 80000, 90000]
}
df = pd.DataFrame(data)
print(df)

plt.bar(df['Name'], df['Salary'], color='orange')
plt.title('Salary of Employees')
plt.xlabel('Name')
plt.ylabel('Salary')
# plt.show()


#save charts
plt.savefig('salary_chart.png')  # Save the chart as a PNG file
plt.show()

