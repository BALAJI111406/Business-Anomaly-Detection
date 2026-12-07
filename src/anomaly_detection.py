
import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/business_transactions.csv")

# Identify business anomalies

# Rule 1: Excessive discount
df["High_Discount_Anomaly"] = df["Discount"] > 0.50

# Rule 2: Negative profit
df["Negative_Profit_Anomaly"] = df["Profit"] < 0

# Rule 3: Unusually high sales
sales_threshold = df["Sales"].quantile(0.99)
df["High_Sales_Anomaly"] = df["Sales"] > sales_threshold

# Rule 4: Unusually high quantity
quantity_threshold = df["Quantity"].quantile(0.99)
df["High_Quantity_Anomaly"] = df["Quantity"] > quantity_threshold

# Count anomalies
print("\n--- ANOMALY DETECTION RESULTS ---")

print("High Discount:",
      df["High_Discount_Anomaly"].sum())

print("Negative Profit:",
      df["Negative_Profit_Anomaly"].sum())

print("High Sales:",
      df["High_Sales_Anomaly"].sum())

print("High Quantity:",
      df["High_Quantity_Anomaly"].sum())

# Save flagged transactions
anomalies = df[
    df[[
        "High_Discount_Anomaly",
        "Negative_Profit_Anomaly",
        "High_Sales_Anomaly",
        "High_Quantity_Anomaly"
    ]].any(axis=1)
]

anomalies.to_csv(
    "reports/detected_anomalies.csv",
    index=False
)

print("\nTotal flagged transactions:", len(anomalies))

# Generate anomaly summary

summary = pd.DataFrame({
    "Anomaly Type": [
        "High Discount",
        "Negative Profit",
        "High Sales",
        "High Quantity"
    ],
    "Number of Transactions": [
        df["High_Discount_Anomaly"].sum(),
        df["Negative_Profit_Anomaly"].sum(),
        df["High_Sales_Anomaly"].sum(),
        df["High_Quantity_Anomaly"].sum()
    ]
})

print("\n--- BUSINESS ANOMALY SUMMARY ---")
print(summary)

# Save summary report
summary.to_csv(
    "reports/anomaly_summary.csv",
    index=False
)

print("\nAnomaly summary saved successfully!")
print("Anomaly report saved successfully!")
