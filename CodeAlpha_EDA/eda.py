import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv")

# Show first 5 rows
print(df.head())

# Dataset information
print(df.info())

# Missing values
print(df.isnull().sum())

# Statistical summary
print(df.describe())

# Category counts
print(df["Category"].value_counts())

# Bar chart
df["Category"].value_counts().plot(kind="bar")

plt.title("Category Count")
plt.xlabel("Category")
plt.ylabel("Count")

plt.show()