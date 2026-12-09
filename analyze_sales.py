"""
Retail Sales Analysis
Run:
    pip install -r requirements.txt
    python analyze_sales.py

Creates a reproducible synthetic retail dataset, summary tables and charts.
The dataset is synthetic and intended only for portfolio demonstration.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
OUT = ROOT / "outputs"
DATA_DIR.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)
DATA = DATA_DIR / "retail_sales.csv"


def create_sample_data(path: Path) -> None:
    """Create reproducible synthetic retail transactions."""
    rng = np.random.default_rng(42)
    n = 900
    dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    categories = np.array(["Electronics", "Home", "Clothing", "Sports", "Books"])
    regions = np.array(["North", "South", "East", "West"])
    category = rng.choice(categories, n, p=[0.20, 0.22, 0.22, 0.20, 0.16])
    region = rng.choice(regions, n)
    units = rng.integers(1, 8, n)
    base_price = rng.uniform(8, 180, n)
    discount = rng.choice([0.0, 0.05, 0.10, 0.15], n, p=[0.55, 0.20, 0.18, 0.07])
    unit_price = np.round(base_price, 2)
    sales = np.round(units * unit_price * (1 - discount), 2)
    cost = np.round(sales * rng.uniform(0.45, 0.75, n), 2)
    df = pd.DataFrame({
        "order_date": rng.choice(dates, n),
        "category": category,
        "region": region,
        "units_sold": units,
        "unit_price": unit_price,
        "discount_rate": discount,
        "sales": sales,
        "cost": cost,
    }).sort_values("order_date")
    df.to_csv(path, index=False)


if not DATA.exists():
    create_sample_data(DATA)

df = pd.read_csv(DATA, parse_dates=["order_date"])
required = {"order_date", "category", "region", "units_sold", "sales", "cost"}
missing_columns = required.difference(df.columns)
if missing_columns:
    raise ValueError(f"Dataset is missing required columns: {sorted(missing_columns)}")

df["profit"] = df["sales"] - df["cost"]
df["month"] = df["order_date"].dt.to_period("M").astype(str)

print("Rows:", len(df))
print("Missing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

monthly = df.groupby("month", as_index=False).agg(
    revenue=("sales", "sum"),
    profit=("profit", "sum"),
    orders=("sales", "size"),
)
category = df.groupby("category", as_index=False).agg(
    revenue=("sales", "sum"),
    profit=("profit", "sum"),
    units=("units_sold", "sum"),
).sort_values("revenue", ascending=False)
region = df.groupby("region", as_index=False).agg(
    revenue=("sales", "sum"),
    profit=("profit", "sum"),
).sort_values("profit", ascending=False)

monthly.to_csv(OUT / "monthly_summary.csv", index=False)
category.to_csv(OUT / "category_summary.csv", index=False)
region.to_csv(OUT / "region_summary.csv", index=False)

plt.figure(figsize=(9, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o")
plt.xticks(rotation=45, ha="right")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig(OUT / "monthly_revenue.png", dpi=160)
plt.close()

plt.figure(figsize=(8, 5))
plt.bar(category["category"], category["revenue"])
plt.title("Revenue by Product Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig(OUT / "revenue_by_category.png", dpi=160)
plt.close()

plt.figure(figsize=(8, 5))
plt.bar(region["region"], region["profit"])
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig(OUT / "profit_by_region.png", dpi=160)
plt.close()

revenue_total = df["sales"].sum()
profit_total = df["profit"].sum()
print("\nOverall revenue:", round(revenue_total, 2))
print("Overall profit:", round(profit_total, 2))
print("Profit margin (%):", round(profit_total / revenue_total * 100, 2))
print("\nRevenue by category:\n", category.to_string(index=False))
print("\nProfit by region:\n", region.to_string(index=False))
print("\nAnalysis complete. Check the outputs/ folder.")
