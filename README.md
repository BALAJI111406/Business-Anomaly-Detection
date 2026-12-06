# Real-Time Business Anomaly Detection System

## Project Overview

The Real-Time Business Anomaly Detection System is a data analytics and machine learning project designed to identify unusual patterns in business transactions.

The project uses simulated e-commerce transaction data to detect potential business issues such as unusually high sales, excessive discounts, and negative profits.

The goal is to help businesses identify suspicious or unusual transactions and make better data-driven decisions.

## Objectives

- Analyse business transaction data.
- Identify data quality issues.
- Detect unusual sales and profit patterns.
- Apply business rules and machine learning techniques.
- Build an interactive dashboard to present anomaly insights.

## Technologies Used

- **Python** – Data analysis and processing
- **Pandas & NumPy** – Data manipulation
- **Matplotlib & Seaborn** – Data visualization
- **Scikit-learn** – Machine learning and anomaly detection
- **PostgreSQL** – Database management
- **Streamlit** – Interactive dashboard
- **Git & GitHub** – Version control and project documentation

## Project Structure

```text
Business-Anomaly-Detection/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── reports/
│   └── day3_data_quality_findings.md
│
├── src/
│   ├── generate_data.py
│   └── data_quality.py
│
├── main.py
├── README.md
└── .gitignore
```

## Dataset Information

The project currently uses a simulated e-commerce transaction dataset containing 1,000 records.

Key columns include:

- Transaction ID
- Transaction Date
- Customer ID
- Product
- Category
- Quantity
- Unit Price
- Discount
- Sales
- Cost
- Profit
- Payment Method
- Anomaly Type

The dataset includes deliberately introduced unusual transactions for testing and evaluation.

## Progress

### Day 1 – Project Setup
- Created the project structure.
- Set up the Python environment.
- Installed required libraries.

### Day 2 – Dataset Generation
- Generated 1,000 simulated e-commerce transactions.
- Introduced different types of unusual business transactions.

### Day 3 – Data Quality Analysis
- Checked missing values.
- Checked duplicate transaction IDs.
- Identified negative profit transactions.
- Identified discounts above 50%.

### Data Quality Results

| Metric | Result |
|---|---:|
| Total records | 1,000 |
| Missing values | 0 |
| Duplicate Transaction IDs | 0 |
| Negative profit records | 10 |
| Discounts above 50% | 5 |

## Upcoming Work

- Exploratory Data Analysis (EDA)
- Business anomaly detection using predefined rules
- Machine learning-based anomaly detection
- PostgreSQL database integration
- Streamlit dashboard development
- Final project documentation

## Expected Outcome

An interactive business analytics dashboard that helps users monitor transactions, identify unusual business patterns, and understand potential financial risks.

## Project Status

Currently under development.

## Author

**Balaji**

GitHub: [BALAJI111406](https://github.com/BALAJI111406)
