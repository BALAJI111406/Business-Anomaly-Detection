
import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("data/raw/business_transactions.csv")

# Step 2: Category-wise sales and profit analysis
category_analysis = df.groupby(
    "Category", dropna=False
)[["Sales", "Profit"]].sum()

print("\n--- CATEGORY-WISE SALES AND PROFIT ---")
print(category_analysis)

# Step 3: Validate totals
print("\n--- DATA VALIDATION ---")

print("Total dataset sales:", df["Sales"].sum())
print("Category sales total:", category_analysis["Sales"].sum())

print("Total dataset profit:", df["Profit"].sum())
print("Category profit total:", category_analysis["Profit"].sum())

# Step 4: Check missing categories
print("\nMissing category values:", df["Category"].isna().sum())

# Step 5: Category record counts
print("\nCategory record counts:")
print(df["Category"].value_counts(dropna=False))

print("\n--- FINAL VALIDATION ---")

print("Overall Sales:", df["Sales"].sum())
print("Category Sales:", category_analysis["Sales"].sum())

print("Overall Profit:", df["Profit"].sum())
print("Category Profit:", category_analysis["Profit"].sum())

print("\nDataset shape:", df.shape)


import matplotlib.pyplot as plt

# Calculate category-wise sales
category_sales = df.groupby("Category")["Sales"].sum()

# Create bar chart
plt.figure(figsize=(9, 5))

category_sales.sort_values(ascending=False).plot(
    kind="bar",
    title="Sales by Product Category"
)

plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()

# Save chart
plt.savefig("reports/category_sales.png")

plt.show()

# Category-wise profit analysis
category_profit = df.groupby("Category")["Profit"].sum()

# Create profit chart
plt.figure(figsize=(9, 5))

category_profit.sort_values(ascending=False).plot(
    kind="bar",
    title="Profit by Product Category"
)

plt.xlabel("Product Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)

plt.tight_layout()

# Save chart
plt.savefig("reports/category_profit.png")

plt.show()

# Daily sales analysis

df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"])

daily_sales = df.groupby(
    df["Transaction_Date"].dt.date
)["Sales"].sum()

print("\n--- DAILY SALES ---")
print(daily_sales)

# Create daily sales trend chart
plt.figure(figsize=(10, 5))

daily_sales.plot(
    kind="line",
    marker="o",
    title="Daily Sales Trend"
)

plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("reports/daily_sales_trend.png")

plt.show()

# Product-wise profit analysis

product_profit = df.groupby("Product")["Profit"].sum()

print("\n--- TOP 5 PROFITABLE PRODUCTS ---")
print(product_profit.sort_values(ascending=False).head(5))

print("\n--- BOTTOM 5 PRODUCTS BY PROFIT ---")
print(product_profit.sort_values().head(5))

# Visualize top 5 products
top_products = product_profit.sort_values(
    ascending=False
).head(5)

plt.figure(figsize=(10, 5))

top_products.plot(
    kind="bar",
    title="Top 5 Profitable Products"
)

plt.xlabel("Product")
plt.ylabel("Total Profit")
plt.xticks(rotation=30)

plt.tight_layout()
plt.savefig("reports/top_profitable_products.png")
plt.show()

