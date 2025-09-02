# Retail Sales Data Analysis Project

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create sample dataset
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [25000, 27000, 30000, 28000, 35000, 40000],
    "Orders": [220, 240, 300, 260, 330, 390],
    "Profit": [5000, 6000, 7000, 6500, 9000, 11000],
    "Top_Product": ["Shoes", "Bags", "Shoes", "Watches", "Shoes", "Bags"]
}

df = pd.DataFrame(data)

# Show dataset
print("Sales Dataset:")
print(df)

# Analysis
print("\n--- Sales Insights ---")
print("Total Sales:", df["Sales"].sum())
print("Average Monthly Sales:", df["Sales"].mean())
print("Highest Sales Month:", df.loc[df["Sales"].idxmax(), "Month"])
print("Total Profit:", df["Profit"].sum())
print("Average Profit Margin (%):", round((df["Profit"].sum()/df["Sales"].sum())*100,2))
print("Most Frequent Top Product:", df["Top_Product"].mode()[0])

# Visualizations
plt.figure(figsize=(8,5))
sns.lineplot(x="Month", y="Sales", data=df, marker="o", label="Sales")
sns.lineplot(x="Month", y="Profit", data=df, marker="o", label="Profit")
plt.title("Monthly Sales & Profit Trend")
plt.legend()
plt.show()

plt.figure(figsize=(8,5))
sns.barplot(x="Month", y="Orders", data=df)
plt.title("Monthly Orders")
plt.show()

plt.figure(figsize=(6,6))
df["Top_Product"].value_counts().plot.pie(autopct="%1.1f%%", shadow=True)
plt.title("Top Selling Products Distribution")
plt.show()

# Correlation
print("\n--- Correlation Analysis ---")
print(df.corr(numeric_only=True))