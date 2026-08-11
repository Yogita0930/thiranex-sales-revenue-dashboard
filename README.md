# THIRANEX Task 1 — Sales & Revenue Analysis Dashboard

## Project Overview
A professional sales analytics dashboard created for the **THIRANEX Skill Development & Future Tech — Data Analytics Internship, Task 1**.

The dashboard focuses on:
- Total Sales
- Total Profit
- Total Quantity
- Profit Margin
- Monthly sales and profit trends
- Top-performing products
- Category performance
- Regional sales contribution
- Action-oriented business insights

## Tools & Technologies
- Python
- Pandas
- Plotly
- Excel / CSV
- HTML + CSS
- Data Visualization

## Dataset
The project includes a realistic sample sales dataset containing:
`Date, Product, Category, Region, Quantity, Sales, Profit`

Date coverage: **January 2025 – June 2026**

> Note: The included dataset is a project-ready sample dataset created for demonstration because no source dataset was attached to the task screenshot. If THIRANEX provided a specific dataset separately, replace `data/sales_data.csv` with that file and rerun the dashboard script.

## How to View the Dashboard
1. Open `dashboard/sales_revenue_dashboard.html` in Chrome/Edge.
2. The dashboard is already generated and ready for presentation.

## How to Rebuild
Install dependencies:

```bash
pip install pandas plotly openpyxl numpy
```

Run:

```bash
python src/build_dashboard.py
```

## Folder Structure

```text
Thiranex_Task1_Sales_Revenue_Dashboard/
├── dashboard/
│   └── sales_revenue_dashboard.html
├── data/
│   ├── sales_data.csv
│   └── sales_data.xlsx
├── docs/
│   ├── project_summary.md
│   └── submission_checklist.md
├── src/
│   └── build_dashboard.py
└── README.md
```

## Business Value
The dashboard converts raw transactional data into decision-ready information. Management can use it to identify revenue trends, compare product and category performance, understand regional contribution, and monitor profitability.

## Internship Deliverable
**Task:** Sales & Revenue Analysis Dashboard  
**Organization:** THIRANEX Skill Development & Future Tech  
**Domain:** Data Analytics  
**Status:** Completed
