
import pandas as pd
import numpy as np
from pathlib import Path

# Reproducible random data
np.random.seed(42)

# Number of transactions
n = 1000

# Product information
products = {
    "Laptop": ("Electronics", 55000),
    "Mobile": ("Electronics", 20000),
    "Headphones": ("Electronics", 2500),
    "Chair": ("Furniture", 6000),
    "Table": ("Furniture", 12000),
    "T-Shirt": ("Fashion", 800),
    "Shoes": ("Fashion", 2500),
    "Watch": ("Accessories", 3500)
}

product_names = list(products.keys())

product = np.random.choice(product_names, n)

category = [products[p][0] for p in product]

unit_price = np.array([products[p][1] for p in product])

quantity = np.random.randint(1, 6, n)

discount = np.random.uniform(0, 0.20, n)

cost_rate = np.random.uniform(0.55, 0.80, n)

# Calculate business metrics
sales = quantity * unit_price * (1 - discount)

cost = quantity * unit_price * cost_rate

profit = sales - cost

# Generate transaction timestamps
dates = (
    pd.Timestamp.now().floor("min")
    - pd.to_timedelta(
        np.random.randint(0, 7 * 24 * 60, n),
        unit="m"
    )
)

# Create dataset
df = pd.DataFrame({
    "Transaction_ID": [f"T{i:04d}" for i in range(1, n + 1)],
    "Transaction_Date": dates,
    "Customer_ID": [
        f"C{np.random.randint(1, 201):04d}"
        for _ in range(n)
    ],
    "Product": product,
    "Category": category,
    "Quantity": quantity,
    "Unit_Price": unit_price,
    "Discount": discount.round(2),
    "Sales": sales.round(2),
    "Cost": cost.round(2),
    "Profit": profit.round(2),
    "Payment_Method": np.random.choice(
        ["UPI", "Credit Card", "Debit Card", "Cash"],
        n
    )
})

# Add controlled anomalies for testing
df["Anomaly_Type"] = "Normal"

# Five unusually high-value transactions
high_sales = df.sample(5, random_state=10).index
df.loc[high_sales, "Sales"] *= 8
df.loc[high_sales, "Profit"] *= 8
df.loc[high_sales, "Anomaly_Type"] = "High Sales"

# Five unusually high-discount transactions
high_discount = df.drop(high_sales).sample(
    5, random_state=20
).index

df.loc[high_discount, "Discount"] = 0.80
df.loc[high_discount, "Sales"] = (
    df.loc[high_discount, "Quantity"]
    * df.loc[high_discount, "Unit_Price"]
    * 0.20
)
df.loc[high_discount, "Profit"] = (
    df.loc[high_discount, "Sales"]
    - df.loc[high_discount, "Cost"]
)
df.loc[high_discount, "Anomaly_Type"] = "High Discount"

# Five negative-profit transactions
negative_profit = df.drop(
    list(high_sales) + list(high_discount)
).sample(5, random_state=30).index

df.loc[negative_profit, "Cost"] = (
    df.loc[negative_profit, "Sales"] * 1.5
)
df.loc[negative_profit, "Profit"] = (
    df.loc[negative_profit, "Sales"]
    - df.loc[negative_profit, "Cost"]
)
df.loc[negative_profit, "Anomaly_Type"] = "Negative Profit"

# Save dataset
output_path = Path("data/raw/business_transactions.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("Dataset generated successfully!")
print("Total transactions:", len(df))
print("\nAnomaly distribution:")
print(df["Anomaly_Type"].value_counts())

print("\nFirst five transactions:")
print(df.head())

print("\nSaved to:", output_path)
