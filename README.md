# Vendor Invoice Intelligence System

_Analyzing vendor efficiency and profitability to support strategic purchasing and inventory decisions using SQL, Python, Power BI and Machine Learning._

---

## Table of Contents
- [Project Overview](#overview)
- [Business Objective](#business-problem)
- [Data Source](#dataset)
- [Tools & Technologies](#tools--technologies)
- [Data Cleaning & Preparation](#data-cleaning--preparation)
- [Exploratory Data Analysis (EDA)](#exploratory-data-analysis-eda)
- [Research Questions & Key Findings](#research-questions--key-findings)
- [Models Used](#models-used)
- [Evaluation Metrics](#evaluation-metrics)
- [Dashboard](#dashboard)
- [Final Recommendations](#final-recommendations)

---

## Overview
This project evaluates vendor performance and retail inventory dynamics to generate strategic insights for purchasing, pricing, and inventory optimization. A complete data pipeline was built using SQL for ETL, Python for analysis, hypothesis testing, and Power BI for visualization.

This project also implements **end-to-end machine learning system** designed to support finance teams by:

1. **Predicting expected freight cost** for vendor invoices.
2. **Flagging high-risk invoices** that require manual review due to abnormal cost, fright or operational patterns.


---

## Business Problem

Effective inventory and sales management are critical in the retail sector. This project aims to:

- Identify underperforming brands needing pricing or promotional adjustments
- Determine vendor contributions to sales and profits
- Analyze the cost-benefit of bulk purchasing
- Investigate inventory turnover inefficiencies
- Statistically validate differences in vendor profitability<br>
  
1.**Freight Cost Prediction(Regression)**  
**Objective**: Predict the expected freight cost for a vendor invoice using quantity, invoice value, and historical bahavior.  
**why it matters:**
- Freight is a non-trivial component of landed cost.
- Poor freight estimation impacts margin analysis and budgeting.
- Early prediction improves procurement planning and vendor negotiaton. 

<p align="center">
  <img src="images/FC.png" alt="Freight Cost Prediction" width="700"/>
</p>


2.**Invoice Risk Flagging(Classification)**  
**Objective**: Predict whether a vendor invoice should be flagged for mannual approval dur to abnormal cost, freight, or delivery patterns.  
**Why it matters**:
- Mannual invoice review does not scale.
- Finance leakage often occurs in large or complex invoices.
- Early risk detection improves audit efficiency and operational control.

<p align="center">
  <img src="images/IF1.png" alt="Invoice Flagging" width= 700" height = 380/>
</p>
---

## Dataset

- Multiple CSV files located in the `/data/` folder (sales, vendors, inventory)
- Summary tables created from ingested data and used for analysis

---

## Tools & Technologies

- SQL (CTEs, Joins, Filtering)
- Python (Pandas, Matplotlib, Seaborn, SciPy, Scikit-Learn)
- Power BI (Interactive Visualization)
- GitHub

---

## Data Cleaning & Preparation

- Removed transactions with:
  - Gross Profit <= 0
  - Profit Margin <= 0
  - Sales Quantity = 0
- Created summary tables with vendor-level metrics
- Converted data types, handled outliers, and merged lookup tables

---

## Exploratory Data Analysis (EDA)

### Negative or Zero Values Detected
- Gross Profit: Minimum = -50,002.78 (loss-making sales)
- Profit Margins: Minimum = negative infinity (sales at zero or below cost)
- Unsold Inventory: Indicates slow-moving stock

### Outlier Identification
- High Freight Costs (up to 257K)
- Large Purchase and Actual Prices

### Correlation Analysis
- Weak correlation between Purchase Price and Profit
- Strong correlation between Purchase Quantity and Sales Quantity (0.999)
- Negative correlation between Profit Margin and Sales Price (-0.179)

---

## Research Questions & Key Findings

1. **Brands for Promotion**  
   Identified 198 brands with low sales but high profit margins.

<p align="center">
  <img src="images/brandforprom.png" alt="Brand For Promotion" width= 500" height = 300/>
</p>

2. **Top Vendors**  
   The top 10 vendors account for 65.69% of total purchases, indicating over-reliance risk.

<p align="center">
  <img src="images/topvendors.png" alt="Top Vendors" width= 500" height = 300/>
</p>

3. **Bulk Purchasing Impact**  
   Large orders resulted in approximately 72% cost savings per unit.

4. **Inventory Turnover**  
   Around \$2.71M worth of inventory remains unsold.

5. **Vendor Profitability**
   - High-performing vendors: Mean Margin = 31.17%
   - Low-performing vendors: Mean Margin = 41.55%

<p align="center">
  <img src="images/vendorprof.png" alt="Vendoe Performance" width= 500" height = 300/>
</p>

6. **Hypothesis Testing**  
   Statistical testing confirmed a significant difference in vendor profit margins, indicating distinct vendor strategies.

---

## Model Used

**Regression (Freight Prediction)**
- Linear Regression (Baseline)
- Decision Tree Regressor
- Random Forest Regressor (Final Model)

**Classification (Invoice Flagging)**
- Logistic Regression (Baseline)
- Decision Tree Classifier
- Random Forest Classifier (Final model with GridSearchCV)

Hyperparameter tuning is performed using GridSearchCV with F1-score to handle class imbalance.

---

## Evaluation Metrics

**Freight Prediction**
- MAE
- RMSE
- R2 Score

**Invoice Flagging**
- Accuracy
- Precision, Recall, F1-Score
- Classification Report
- Feature Importance Analysis

---
## Dashboard

The Power BI dashboard includes:

- Vendor-wise Sales and Profit Margins
- Top Preforming Vendors and Brands
- Unsold Item Worth
- Percentage contribution of Top Performing vendors
- Total Sales vs Profit Margin

<p align="center">
  <img src="images/VA1_Dashboard.png" alt="Vendor Performance Dashboard" width="700"/>
</p>
---

## End-to-End Application

A Streamlit application demonstrates the compltete pipeline

- Input invoice details
- Predict expected freight
- Flag invoices in real time
- Provide human readable explanation

## Final Recommendations

- Diversify the vendor base to reduce dependency risk
- Optimize bulk order strategies
- Reprice slow-moving, high-margin brands
- Clear unsold inventory strategically
- Improve marketing for underperforming vendors

---