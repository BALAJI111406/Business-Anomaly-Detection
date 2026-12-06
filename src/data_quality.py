
import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/business_transactions.csv")

# Display first 5 records
print(df.head())

# Display dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())

# Display data types
print("\nData Types:")
print(df.dtypes)
print("\nMissing Values:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())
print("\nDuplicate Transactions:")
print(df.duplicated(subset=["Transaction_ID"]).sum())

print("\nNegative Sales:")
print((df["Sales"] < 0).sum())

print("\nNegative Profit:")
print((df["Profit"] < 0).sum())

print("\nHigh Discounts (above 50%):")
print((df["Discount"] > 0.50).sum())

print("\nZero Quantity:")
print((df["Quantity"] == 0).sum())

print("\n========== DATA QUALITY REPORT ==========")

print("Total Records:", len(df))

print("Total Columns:", len(df.columns))

print("Missing Values:", df.isnull().sum().sum())

print(
    "Duplicate Transaction IDs:",
    df["Transaction_ID"].duplicated().sum()
)

print("Negative Sales:", (df["Sales"] < 0).sum())

print("Negative Profit:", (df["Profit"] < 0).sum())

print("High Discounts:", (df["Discount"] > 0.50).sum())

print("Zero Quantity:", (df["Quantity"] == 0).sum())

print("=========================================")