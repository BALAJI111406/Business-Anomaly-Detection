# Data Quality Analysis

## Project: Real-Time Business Anomaly Detection System

### Dataset Summary

| Metric | Result |
|---|---:|
| Total transactions | 1,000 |
| Missing values | 0 |
| Duplicate transaction IDs | 0 |
| Negative profit transactions | 10 |
| Discounts above 50% | 5 |


### Business Findings

1. The dataset contains no missing values.
2. All transaction IDs are unique.
3. Ten transactions have negative profit.
4. Five transactions have discounts exceeding 50%.
5. High discounts can contribute to negative profitability.

### Conclusion

The dataset passed basic completeness and uniqueness checks. However, some transactions contain unusual business conditions that require further investigation.

These records will be retained for anomaly detection rather than deleted during data cleaning.


# Exploratory Data Analysis (EDA)

## Project: Business Anomaly Detection System

### 1. Business Performance

| Metric | Result |
|---|---:|
| Total Revenue | ₹3,62,50,882.91 |
| Total Profit | ₹84,00,328.48 |
| Average Order Value | ₹36,250.88 |
| Profitable Transactions | 990 |
| Loss-Making Transactions | 10 |

### 2. Category Analysis

- Electronics recorded the highest sales.
- Furniture ranked second.
- Fashion recorded the lowest sales.

### 3. Product Profitability

**Top 5 products by profit:**
1. Laptop
2. Mobile
3. Table
4. Chair
5. Watch

**Bottom 5 products by profit:**
1. T-Shirt
2. Headphones
3. Shoes
4. Watch
5. Chair

### 4. Business Insights

- Electronics is the leading category in the current analysis.
- Laptop is the highest-profit product.
- Ten transactions generated negative profit and require investigation.
- Product and category performance can help management make better business decisions.

### 5. Conclusion

Exploratory Data Analysis helped identify business performance patterns, category-level trends and product profitability.

Further validation of category totals and daily sales trends is required before finalizing the business conclusions.

### Project Status

# Business Anomaly Detection Findings

## 1. Project Objective
The objective was to identify unusual business transactions using rule-based anomaly detection.

## 2. Anomaly Detection Results

| Anomaly Type | Transactions |
|---|---:|
| High Discount | 5 |
| Negative Profit | 10 |
| High Sales | 10 |
| High Quantity | 0 |

## 3. Business Insights

- **High Discount:** 5 transactions had discounts greater than 50%. These may require review to ensure discounts are authorized.
- **Negative Profit:** 10 transactions resulted in losses. These should be investigated to understand their causes.
- **High Sales:** 10 transactions had unusually high sales values. These may represent large orders or exceptional sales.
- **High Quantity:** No transactions crossed the high-quantity threshold.

## 4. Methodology
- Used rule-based anomaly detection.
- Identified discounts greater than 0.5 (50%).
- Identified transactions with negative profit.
- Used the 99th percentile to identify unusually high sales and quantities.
- Exported detected transactions and summary results into CSV files.

## 5. Output Files
- detected_anomalies.csv
- anomaly_summary.csv
- anomaly_summary.png

## 6. Conclusion
The system identified unusual transactions that may need further business investigation. These findings can help businesses monitor losses, review discounts and understand unusually large transactions.

**Project Status:**  – Completed
