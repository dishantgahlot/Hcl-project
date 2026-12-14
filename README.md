# Sales Performance Dashboard

**HCL Career Shaper – Project 1 | Domain: Retail and E-Commerce**

End-to-end sales performance analytics project studying sales, profit, orders, products, customers, and regions using the **Sample Superstore** dataset (2014–2017, 9,994 rows, 21 columns).

---

## Executive KPI Summary

| KPI | Value | Definition |
|---|---:|---|
| **Total Sales** | **$2,297,200.86** | `SUM(Sales)` |
| **Total Profit** | **$286,397.02** | `SUM(Profit)` |
| **Total Orders** | **5,009** | `DISTINCTCOUNT(Order ID)` |
| **Units Sold** | **37,873** | `SUM(Quantity)` |
| **Average Order Value** | **$458.61** | `Total Sales / Distinct Orders` |
| **Profit Margin** | **12.47%** | `Total Profit / Total Sales` |

---

## Key Findings

- **Top Region:** **West** leads with **$725,457.82** in sales, **$108,418.45** in profit, and **1,611** orders.
- **Top Category:** **Technology** is the highest-grossing category at **$836,154.03** in sales and **$145,454.95** in profit (**6,939** units).
- **Top Product:** **Canon imageCLASS 2200 Advanced Copier** generated **$61,599.82** in sales and **$25,199.93** in profit across **20** units (**40.91%** margin).
- **Peak Sales Month:** **November 2017** recorded the highest monthly sales at **$118,447.83** (**261** orders, **$9,690.10** profit).
- **Loss-Making Area:** The **Tables** sub-category has a negative total profit, and **1,871** loss-making transaction rows were validated and retained in the dataset for accurate profitability reporting.

---

## Data Quality Checks

All 14 data quality checks are documented in [`data/Data_Quality_Report.csv`](data/Data_Quality_Report.csv):

- **9,994** source rows and **21** columns verified.
- **0** missing cells, **0** duplicate `Row ID` values, **0** exact duplicate rows.
- **0** invalid order/ship dates, **0** ship dates earlier than order dates, **0** negative sales rows.
- **1,871** negative profit rows identified as valid loss-making transactions and retained.

---

## Repository Structure

```text
Hcl-project/
├── dashboard/
│   ├── index.html                   # Interactive 2-page web dashboard (Overview + Product Detail)
│   ├── styles.css                   # Power BI-inspired responsive styling
│   └── app.js                       # Interactive slicers, SVG charts, and drill-through logic
├── data/
│   ├── Data_Quality_Report.csv      # 14-point data quality validation report
│   ├── kpis.csv                     # 6 core executive KPIs
│   ├── monthly_summary.csv          # 48-month (2014–2017) sales, profit, and orders
│   ├── region_summary.csv           # Regional breakdown (West, East, Central, South)
│   ├── category_summary.csv         # Category breakdown (Technology, Furniture, Office Supplies)
│   ├── segment_summary.csv          # Customer segment breakdown (Consumer, Corporate, Home Office)
│   └── top_products.csv             # Top 20 products by sales
├── python/
│   └── sales_analysis.py            # Data quality checks, KPI computation & reconciliation
├── sql/
│   ├── oracle_schema.sql            # Oracle DDL (customers, products, superstore_sales, v_monthly_sales)
│   ├── oracle_analysis_queries.sql  # Oracle SQL joins, GROUP BY, DENSE_RANK window query, view queries
│   └── sqlite_validate.py           # Runnable SQLite validation against summary tables or raw CSV
├── tests/
│   └── test_project.py              # Unit tests for KPIs, data quality report & SQLite queries
├── requirements.txt
└── README.md
```

---

## How to Run

### 1. Run Python Reconciliation & Data Quality Analysis
```bash
python python/sales_analysis.py
```
To run against a local copy of the raw Kaggle `Sample - Superstore.csv`:
```bash
python python/sales_analysis.py --input path/to/Sample-Superstore.csv
```

### 2. Validate SQL Logic in SQLite
```bash
python sql/sqlite_validate.py
```

### 3. Run Unit Tests
```bash
python -m unittest discover -s tests -v
```

### 4. View Interactive Dashboard
Open [`dashboard/index.html`](dashboard/index.html) directly in any browser, or serve locally:
```bash
python -m http.server 8000 --directory dashboard
```
Then visit `http://localhost:8000`.

---

## HCL Submission & Power BI Notes

- The interactive Power BI file (`.pbix`) is retained locally because the HCL portal does not accept `.pbix` uploads; `Sales_Performance_Dashboard.pdf` provides the static two-page export (`Sales Overview` and `Product Performance Detail`).
- Oracle SQL scripts in [`sql/oracle_schema.sql`](sql/oracle_schema.sql) and [`sql/oracle_analysis_queries.sql`](sql/oracle_analysis_queries.sql) are ready for Oracle execution; query logic has been verified in SQLite via [`sql/sqlite_validate.py`](sql/sqlite_validate.py).
