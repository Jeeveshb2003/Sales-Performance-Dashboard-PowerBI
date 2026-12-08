"""
Sales Performance Dashboard - Data Preparation & EDA
Python script for cleaning and exploring the Superstore dataset.
Run this before loading into Power BI if you want additional features.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('../data/superstore_dataset.csv')

print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nData types:\n", df.dtypes)
print("\nMissing values:\n", df.isnull().sum())

# Convert dates
df['order_date'] = pd.to_datetime(df['order_date'])
df['ship_date'] = pd.to_datetime(df['ship_date'])

# Feature engineering
df['order_year'] = df['order_date'].dt.year
df['order_month'] = df['order_date'].dt.month
df['order_month_name'] = df['order_date'].dt.strftime('%B')
df['ship_days'] = (df['ship_date'] - df['order_date']).dt.days
df['profit_margin_pct'] = (df['profit'] / df['sales']) * 100

print("\nBasic Stats:")
print(df[['sales', 'profit', 'quantity', 'discount']].describe())

# Top categories
print("\nSales by Category:")
print(df.groupby('category')['sales'].sum().sort_values(ascending=False))

print("\nProfit by Category:")
print(df.groupby('category')['profit'].sum().sort_values(ascending=False))

# Save cleaned version (optional)
df.to_csv('../data/superstore_cleaned.csv', index=False)
print("\nCleaned data saved to data/superstore_cleaned.csv")

# Simple plots (uncomment to generate)
# plt.figure(figsize=(10,6))
# sns.barplot(data=df.groupby('category')['sales'].sum().reset_index(), x='category', y='sales')
# plt.title('Sales by Category')
# plt.savefig('../docs/sales_by_category.png')
# plt.show()

print("\nData preparation complete. Ready for Power BI.")
