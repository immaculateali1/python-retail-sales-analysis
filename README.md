# Retail Sales Analysis with Python

An end-to-end exploratory data analysis project using Python, Pandas and Matplotlib. It generates a reproducible synthetic retail dataset, checks data quality, calculates revenue and profit, compares product categories and regions, and creates charts.

> **Data note:** The dataset is synthetic and generated locally by the script. It is for portfolio demonstration only and is not real customer or company data.

## Business questions
1. How does revenue change month by month?
2. Which product categories contribute the most revenue?
3. Which regions generate the most profit?
4. What is the overall profit margin?

## Tools
- Python
- NumPy
- Pandas
- Matplotlib

## Run locally
```bash
pip install -r requirements.txt
python analyze_sales.py
```

The script creates `data/retail_sales.csv`, summary CSV files and PNG charts in `outputs/`. The random seed is fixed so the sample data is reproducible.

## Project structure
```text
python-retail-sales-analysis/
├── data/                  # Generated synthetic dataset
├── outputs/               # Summary tables and charts
├── analyze_sales.py
├── requirements.txt
└── README.md
```

## Portfolio integrity
This is a self-directed demonstration project using synthetic data. Do not present it as paid client work or as analysis of a real business dataset. Be prepared to explain the data generation, calculations, and visualizations.
