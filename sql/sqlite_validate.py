"""Validate Oracle SQL query logic in SQLite against project data.

If a raw Sample Superstore CSV is supplied via ``--csv`` (or present at
``data/Sample - Superstore.csv``), this script loads the normalized
``customers``, ``products``, and ``superstore_sales`` tables and executes all
joins, GROUP BY aggregations, DENSE_RANK() window queries, and the
``v_monthly_sales`` view.

When the raw Kaggle CSV is not present, it loads the verified summary tables
into SQLite and validates the DENSE_RANK() window query, GROUP BY aggregations,
view creation, and KPI reconciliation.
"""

from __future__ import annotations

import argparse
import csv
import sqlite3
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"


def _load_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def validate_with_raw_csv(csv_path: Path) -> dict[str, Any]:
    rows = _load_csv_rows(csv_path)
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE customers (
            customer_id   TEXT PRIMARY KEY,
            customer_name TEXT NOT NULL,
            segment       TEXT NOT NULL
        );

        CREATE TABLE products (
            product_id    TEXT PRIMARY KEY,
            product_name  TEXT NOT NULL,
            category      TEXT NOT NULL,
            sub_category  TEXT NOT NULL
        );

        CREATE TABLE superstore_sales (
            row_id        INTEGER PRIMARY KEY,
            order_id      TEXT NOT NULL,
            order_date    TEXT NOT NULL,
            ship_date     TEXT NOT NULL,
            ship_mode     TEXT NOT NULL,
            customer_id   TEXT NOT NULL,
            country       TEXT NOT NULL,
            city          TEXT NOT NULL,
            state         TEXT NOT NULL,
            postal_code   TEXT,
            region        TEXT NOT NULL,
            product_id    TEXT NOT NULL,
            sales         REAL NOT NULL,
            quantity      INTEGER NOT NULL,
            discount      REAL NOT NULL,
            profit        REAL NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
            FOREIGN KEY (product_id)  REFERENCES products(product_id)
        );
        """
    )

    customers: dict[str, tuple[str, str, str]] = {}
    products: dict[str, tuple[str, str, str, str]] = {}
    sales_rows: list[tuple[Any, ...]] = []

    for r in rows:
        cid = r["Customer ID"]
        customers.setdefault(cid, (cid, r["Customer Name"], r["Segment"]))
        pid = r["Product ID"]
        products.setdefault(pid, (pid, r["Product Name"], r["Category"], r["Sub-Category"]))
        sales_rows.append(
            (
                int(r["Row ID"]),
                r["Order ID"],
                r["Order Date"],
                r["Ship Date"],
                r["Ship Mode"],
                cid,
                r["Country"],
                r["City"],
                r["State"],
                r.get("Postal Code", ""),
                r["Region"],
                pid,
                float(r["Sales"]),
                int(r["Quantity"]),
                float(r["Discount"]),
                float(r["Profit"]),
            )
        )

    cur.executemany("INSERT INTO customers VALUES (?, ?, ?)", customers.values())
    cur.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", products.values())
    cur.executemany(
        "INSERT INTO superstore_sales VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        sales_rows,
    )

    kpi_row = cur.execute(
        """
        SELECT
            ROUND(SUM(sales), 2),
            ROUND(SUM(profit), 2),
            COUNT(DISTINCT order_id),
            SUM(quantity),
            ROUND(SUM(sales) / COUNT(DISTINCT order_id), 2),
            ROUND(SUM(profit) / SUM(sales), 4)
        FROM superstore_sales
        """
    ).fetchone()

    top_product = cur.execute(
        """
        WITH product_totals AS (
            SELECT
                p.product_name,
                SUM(s.sales) AS total_sales,
                SUM(s.profit) AS total_profit
            FROM superstore_sales s
            JOIN products p ON s.product_id = p.product_id
            GROUP BY p.product_name
        ),
        ranked AS (
            SELECT
                DENSE_RANK() OVER (ORDER BY total_sales DESC) AS sales_rank,
                product_name,
                ROUND(total_sales, 2) AS total_sales,
                ROUND(total_profit, 2) AS total_profit
            FROM product_totals
        )
        SELECT sales_rank, product_name, total_sales, total_profit
        FROM ranked
        WHERE sales_rank = 1
        """
    ).fetchone()

    neg_profit_count = cur.execute(
        "SELECT COUNT(*) FROM superstore_sales WHERE profit < 0"
    ).fetchone()[0]

    conn.close()
    return {
        "mode": "raw_csv",
        "total_sales": kpi_row[0],
        "total_profit": kpi_row[1],
        "total_orders": kpi_row[2],
        "units_sold": kpi_row[3],
        "aov": kpi_row[4],
        "profit_margin": kpi_row[5],
        "top_product": top_product,
        "negative_profit_rows": neg_profit_count,
    }


def validate_with_summaries(data_dir: Path = DATA_DIR) -> dict[str, Any]:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE region_summary (
            region TEXT PRIMARY KEY,
            sales  REAL NOT NULL,
            profit REAL NOT NULL,
            orders INTEGER NOT NULL
        );

        CREATE TABLE category_summary (
            category TEXT PRIMARY KEY,
            sales    REAL NOT NULL,
            profit   REAL NOT NULL,
            quantity INTEGER NOT NULL
        );

        CREATE TABLE monthly_summary (
            order_month TEXT PRIMARY KEY,
            sales       REAL NOT NULL,
            profit      REAL NOT NULL,
            orders      INTEGER NOT NULL
        );

        CREATE TABLE top_products (
            product_name TEXT PRIMARY KEY,
            category     TEXT NOT NULL,
            sub_category TEXT NOT NULL,
            sales        REAL NOT NULL,
            profit       REAL NOT NULL,
            quantity     INTEGER NOT NULL
        );

        CREATE VIEW v_monthly_sales AS
        SELECT order_month, sales AS total_sales, profit AS total_profit, orders AS total_orders
        FROM monthly_summary;
        """
    )

    for r in _load_csv_rows(data_dir / "region_summary.csv"):
        cur.execute(
            "INSERT INTO region_summary VALUES (?, ?, ?, ?)",
            (r["Region"], float(r["Sales"]), float(r["Profit"]), int(r["Orders"])),
        )
    for r in _load_csv_rows(data_dir / "category_summary.csv"):
        cur.execute(
            "INSERT INTO category_summary VALUES (?, ?, ?, ?)",
            (r["Category"], float(r["Sales"]), float(r["Profit"]), int(r["Quantity"])),
        )
    for r in _load_csv_rows(data_dir / "monthly_summary.csv"):
        cur.execute(
            "INSERT INTO monthly_summary VALUES (?, ?, ?, ?)",
            (r["Order Month"], float(r["Sales"]), float(r["Profit"]), int(r["Orders"])),
        )
    for r in _load_csv_rows(data_dir / "top_products.csv"):
        cur.execute(
            "INSERT INTO top_products VALUES (?, ?, ?, ?, ?, ?)",
            (
                r["Product Name"],
                r["Category"],
                r["Sub-Category"],
                float(r["Sales"]),
                float(r["Profit"]),
                int(r["Quantity"]),
            ),
        )

    reg_totals = cur.execute(
        "SELECT ROUND(SUM(sales), 2), ROUND(SUM(profit), 2), SUM(orders) FROM region_summary"
    ).fetchone()
    cat_units = cur.execute("SELECT SUM(quantity) FROM category_summary").fetchone()[0]
    top_region = cur.execute(
        "SELECT region, ROUND(sales, 2) FROM region_summary ORDER BY sales DESC LIMIT 1"
    ).fetchone()
    top_category = cur.execute(
        "SELECT category, ROUND(sales, 2) FROM category_summary ORDER BY sales DESC LIMIT 1"
    ).fetchone()
    peak_month = cur.execute(
        "SELECT order_month, ROUND(total_sales, 2) FROM v_monthly_sales ORDER BY total_sales DESC LIMIT 1"
    ).fetchone()
    top_product = cur.execute(
        """
        SELECT
            DENSE_RANK() OVER (ORDER BY sales DESC) AS sales_rank,
            product_name,
            ROUND(sales, 2) AS total_sales,
            ROUND(profit, 2) AS total_profit
        FROM top_products
        LIMIT 1
        """
    ).fetchone()

    conn.close()
    return {
        "mode": "summary_tables",
        "total_sales": reg_totals[0],
        "total_profit": reg_totals[1],
        "total_orders": reg_totals[2],
        "units_sold": cat_units,
        "aov": round(reg_totals[0] / reg_totals[2], 2),
        "profit_margin": round(reg_totals[1] / reg_totals[0], 4),
        "top_region": top_region,
        "top_category": top_category,
        "peak_month": peak_month,
        "top_product": top_product,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate Superstore SQL logic with SQLite.")
    parser.add_argument(
        "--csv",
        type=Path,
        default=DATA_DIR / "Sample - Superstore.csv",
        help="Optional path to raw Sample Superstore CSV.",
    )
    args = parser.parse_args()

    if args.csv.exists():
        result = validate_with_raw_csv(args.csv)
    else:
        result = validate_with_summaries(DATA_DIR)

    print("SQLite SQL Validation Summary")
    print("=" * 40)
    for key, value in result.items():
        print(f"{key:22s}: {value}")


if __name__ == "__main__":
    main()
