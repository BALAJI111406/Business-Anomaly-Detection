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