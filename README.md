# E-Commerce Sales & Inventory Analytics Dashboard

A Streamlit dashboard built on a synthetic e-commerce order dataset to analyze
sales performance and flag inventory issues — the kind of internal tool a
retail/e-commerce analytics team would use to monitor day-to-day operations.

## Features
- **Revenue & order KPIs** — total revenue, order count, units sold, low-stock alert count
- **Revenue trend over time** — daily revenue line chart with date-range filtering
- **Top 10 products by revenue** — bar chart ranking best sellers
- **Category-wise revenue breakdown** — compare performance across product categories
- **Low stock inventory alerts** — flags products that have fallen below their reorder level
- **Category and date filters** in the sidebar for interactive drill-down

## Tech Stack
- Python
- Pandas (data aggregation: groupby, filtering, sorting)
- Streamlit (interactive web dashboard, caching with `st.cache_data`)

## How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
Then open the local URL Streamlit prints in your terminal (usually `http://localhost:8501`).

## Project Structure
```
ecommerce_dashboard/
├── app.py                 # Streamlit dashboard logic
├── data/
│   ├── sales_data.csv     # Order-level transaction data
│   └── stock_data.csv     # Current stock levels per product
├── requirements.txt
└── README.md
```

## Data
The dataset is synthetically generated to simulate ~110 days of order activity
across 5 categories (Electronics, Fashion, Home & Kitchen, Books, Beauty) with
25 tracked products, including realistic price, quantity, and stock-level variation.

## Possible Extensions
- Add a "frequently bought together" recommendation feature using co-occurrence analysis
- Forecast next week's demand per category using a simple moving average
- Export low-stock alerts as a downloadable CSV/email report
