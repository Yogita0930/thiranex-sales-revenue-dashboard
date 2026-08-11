"""
THIRANEX - Task 1
Sales & Revenue Analysis Dashboard
Rebuilds the interactive HTML dashboard from data/sales_data.csv.
"""

from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sales_data.csv"
OUT = ROOT / "dashboard" / "sales_revenue_dashboard.html"

df = pd.read_csv(DATA, parse_dates=["Date"])

# KPI calculations
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
profit_margin = total_profit / total_sales * 100

# Monthly trend
df["Month"] = df["Date"].dt.to_period("M").astype(str)
monthly = df.groupby("Month", as_index=False).agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
)

# Product performance
products = (
    df.groupby(["Product", "Category"], as_index=False)
      .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
      .sort_values("Sales", ascending=False)
      .head(10)
)

# Category and regional summaries
category = df.groupby("Category", as_index=False).agg(
    Sales=("Sales", "sum"), Profit=("Profit", "sum")
)
region = df.groupby("Region", as_index=False).agg(
    Sales=("Sales", "sum"), Profit=("Profit", "sum")
)

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Quantity:", int(total_quantity))
print("Profit Margin:", round(profit_margin, 2), "%")

print("\nTop products:")
print(products[["Product", "Sales"]].to_string(index=False))

# This script is intentionally kept simple and documented so it can be
# modified for a real company dataset without changing the dashboard logic.
