#zomato data analysis
# importing the libraries

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Loading the dataset
dataframe = pd.read_csv(r'c:\Users\User\Downloads\Zomato-data-.csv')
print("--Restaurant Dataset--")
print(dataframe.head())

# Checking the data
print("--Information of Dataset--")
print(dataframe.info())
print(dataframe.describe())
print(dataframe.columns)

# Convert the data type of column -  rate
def handlerate(value):
    value = str(value).split('/')
    value = value[0];
    return float(value)

dataframe['rate']=dataframe['rate'].apply(handlerate)
print("--Changing the value in float-")
print(dataframe.head())

# Visualizing the data

# Distribution of restaurant ratings
plt.figure(figsize=(12,6))
sns.countplot(x='rate', data=dataframe)
plt.title('Count of Restaurants by Rating')
plt.xlabel('Rating')
plt.ylabel('Count')
plt.show()
# Conclusion - The majority restaurants receive a rating of 3.8

# Distribution of restaurant votes
grouped_data = dataframe.groupby('listed_in(type)')['votes'].sum()
plt.figure(figsize=(12,6))
sns.barplot(x=grouped_data.index, y=grouped_data.values)
plt.title('Total Votes by Restaurant Type')
plt.xlabel('Restaurant Type')
plt.ylabel('Total Votes')
plt.xticks(rotation=45)
plt.show()
# Conclusion - The majority restaurants type is Casual Dining

# Calculating the average cost for two people
avg_cost = dataframe['approx_cost(for two people)'].mean()
print("Average cost for two people:", avg_cost)

dataframe['approx_cost(for two people)'].plot(kind='hist', bins=20, edgecolor='black')
plt.xlabel("Approx Cost for Two People")
plt.title("Distribution of Restaurant Costs")
plt.show()
# Conclusion - The average cost for two people is Rs.290

# Count of Restaurants by Table Booking
sns.countplot(x='book_table', data=dataframe, palette='pastel')
plt.title("Count of Restaurants (Table Booking: Yes vs No)")
plt.xlabel("Table Booking")
plt.ylabel("Count")
plt.show()
# Conclusion - The majority restaurants do not offer table booking
print(dataframe['book_table'].value_counts())
# Conclusion - There are only 8 restaurants that offer table booking

# Which mode receives the highest rating?
sns.barplot(x='book_table', y='rate', data=dataframe, palette='muted', estimator='mean')
plt.title("Average Rating by Table Booking Availability")
plt.show()

# Average rating for Yes vs No table booking
avg_rating = dataframe.groupby('book_table')['rate'].mean()
print(avg_rating)
# Conclusion - Restaurants with table booking have a higher average rating

