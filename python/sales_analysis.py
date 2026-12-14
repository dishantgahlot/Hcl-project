"""Sales Performance Analysis & Data Quality Reconciliation.

HCL Career Shaper - Project 1 | Domain: Retail and e-commerce.
Supports both full analysis from the raw Sample Superstore CSV and
cross-table reconciliation against the verified summary datasets in ``data/``.
"""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"

EXPECTED_KPIS = {
    "Total Sales": 2297200.8603,
    "Total Profit": 286397.0217,
    "Total Orders": 5009,
    "Units Sold": 37873,
    "Average Order Value": 458.614665661809,
    "Profit Margin": 0.124672172403156,
}


def _parse_date(value: str) -> datetime | None:
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(value.strip(), fmt)
        except ValueError:
            continue
    return None


def _is_float(value: str) -> bool:
    try:
        float(value)
        return True
    except (TypeError, ValueError):
        return False


def _is_int(value: str) -> bool:
    try:
        return float(value).is_integer()
    except (TypeError, ValueError):
        return False


def read_csv_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = list(reader.fieldnames or [])
        return fieldnames, list(reader)


def run_quality_checks(
    fieldnames: list[str], rows: list[dict[str, str]]
) -> list[tuple[str, int, str]]:
    """Run the 14 data quality checks matching Data_Quality_Report.csv."""
    seen_row_ids: set[str] = set()
    dup_row_ids = 0
    seen_tuples: set[tuple[str, ...]] = set()
    exact_dups = 0
    missing_cells = 0
    invalid_order_dates = 0
    invalid_ship_dates = 0
    ship_before_order = 0
    negative_sales = 0
    negative_profit = 0
    invalid_sales = 0
    invalid_profit = 0
    invalid_quantity = 0
    invalid_discount = 0

    for row in rows:
        row_tuple = tuple(row.get(col, "") for col in fieldnames)
        if row_tuple in seen_tuples:
            exact_dups += 1
        seen_tuples.add(row_tuple)

        rid = row.get("Row ID", "")
        if rid in seen_row_ids:
            dup_row_ids += 1
        seen_row_ids.add(rid)

        for col in fieldnames:
            if row.get(col, "").strip() == "":
                missing_cells += 1

        od = _parse_date(row.get("Order Date", ""))
        sd = _parse_date(row.get("Ship Date", ""))
        if od is None:
            invalid_order_dates += 1
        if sd is None:
            invalid_ship_dates += 1
        if od is not None and sd is not None and sd < od:
            ship_before_order += 1

        if not _is_float(row.get("Sales", "")):
            invalid_sales += 1
        elif float(row["Sales"]) < 0:
            negative_sales += 1

        if not _is_float(row.get("Profit", "")):
            invalid_profit += 1
        elif float(row["Profit"]) < 0:
            negative_profit += 1

        if not _is_int(row.get("Quantity", "")):
            invalid_quantity += 1

        if not _is_float(row.get("Discount", "")):
            invalid_discount += 1

    return [
        ("Source rows", len(rows), f"{len(rows):,} rows in supplied CSV"),
        ("Columns", len(fieldnames), f"{len(fieldnames)} columns"),
        ("Duplicate Row ID", dup_row_ids, "No repeated Row ID values" if dup_row_ids == 0 else "Repeated Row IDs found"),
        ("Exact duplicate rows", exact_dups, "No fully repeated rows" if exact_dups == 0 else "Repeated rows found"),
        ("Missing cells", missing_cells, "No blank cells found" if missing_cells == 0 else "Blank cells found"),
        ("Invalid Order Date", invalid_order_dates, "All order dates could be read" if invalid_order_dates == 0 else "Unreadable order dates"),
        ("Invalid Ship Date", invalid_ship_dates, "All ship dates could be read" if invalid_ship_dates == 0 else "Unreadable ship dates"),
        ("Ship date before order date", ship_before_order, "No ship date earlier than order date" if ship_before_order == 0 else "Ship date earlier than order date"),
        ("Negative Sales rows", negative_sales, "No negative sales values" if negative_sales == 0 else "Negative sales found"),
        ("Negative Profit rows", negative_profit, "Valid loss-making rows; kept in analysis"),
        ("Invalid Sales values", invalid_sales, "Numeric values checked"),
        ("Invalid Profit values", invalid_profit, "Numeric values checked"),
        ("Invalid Quantity values", invalid_quantity, "Numeric values checked"),
        ("Invalid Discount values", invalid_discount, "Numeric values checked"),
    ]


def compute_kpis(rows: list[dict[str, str]]) -> dict[str, Any]:
    total_sales = sum(float(r["Sales"]) for r in rows)
    total_profit = sum(float(r["Profit"]) for r in rows)
    total_orders = len({r["Order ID"] for r in rows})
    units_sold = sum(int(float(r["Quantity"])) for r in rows)
    aov = total_sales / total_orders if total_orders else 0.0
    margin = total_profit / total_sales if total_sales else 0.0
    return {
        "Total Sales": round(total_sales, 4),
        "Total Profit": round(total_profit, 4),
        "Total Orders": total_orders,
        "Units Sold": units_sold,
        "Average Order Value": aov,
        "Profit Margin": margin,
    }


def analyze_raw_csv(csv_path: Path) -> dict[str, Any]:
    fieldnames, rows = read_csv_rows(csv_path)
    quality = run_quality_checks(fieldnames, rows)
    kpis = compute_kpis(rows)

    by_region: dict[str, float] = defaultdict(float)
    by_category: dict[str, float] = defaultdict(float)
    for r in rows:
        by_region[r["Region"]] += float(r["Sales"])
        by_category[r["Category"]] += float(r["Sales"])

    return {
        "quality": quality,
        "kpis": kpis,
        "top_region": max(by_region.items(), key=lambda kv: kv[1]),
        "top_category": max(by_category.items(), key=lambda kv: kv[1]),
    }


def verify_summary_reconciliation(data_dir: Path = DATA_DIR) -> dict[str, Any]:
    """Cross-check all summary CSVs in data/ against expected KPI totals."""
    _, kpi_rows = read_csv_rows(data_dir / "kpis.csv")
    kpis = {r["KPI"]: float(r["Value"]) for r in kpi_rows}

    _, region_rows = read_csv_rows(data_dir / "region_summary.csv")
    _, category_rows = read_csv_rows(data_dir / "category_summary.csv")
    _, segment_rows = read_csv_rows(data_dir / "segment_summary.csv")
    _, monthly_rows = read_csv_rows(data_dir / "monthly_summary.csv")
    _, dq_rows = read_csv_rows(data_dir / "Data_Quality_Report.csv")

    checks = {
        "kpi_total_sales_matches_region": abs(
            kpis["Total Sales"] - sum(float(r["Sales"]) for r in region_rows)
        ) < 1e-3,
        "kpi_total_sales_matches_category": abs(
            kpis["Total Sales"] - sum(float(r["Sales"]) for r in category_rows)
        ) < 1e-3,
        "kpi_total_sales_matches_segment": abs(
            kpis["Total Sales"] - sum(float(r["Sales"]) for r in segment_rows)
        ) < 1e-3,
        "kpi_total_sales_matches_monthly": abs(
            kpis["Total Sales"] - sum(float(r["Sales"]) for r in monthly_rows)
        ) < 1e-3,
        "kpi_total_profit_matches_region": abs(
            kpis["Total Profit"] - sum(float(r["Profit"]) for r in region_rows)
        ) < 1e-3,
        "kpi_units_matches_category": int(kpis["Units Sold"])
        == sum(int(r["Quantity"]) for r in category_rows),
        "kpi_orders_matches_region": int(kpis["Total Orders"])
        == sum(int(r["Orders"]) for r in region_rows),
        "data_quality_row_count_is_9994": any(
            r["Check"] == "Source rows" and int(r["Result"]) == 9994 for r in dq_rows
        ),
    }

    if not all(checks.values()):
        failed = [k for k, v in checks.items() if not v]
        raise ValueError(f"Reconciliation failed for: {', '.join(failed)}")

    return {
        "kpis": kpis,
        "checks_passed": len(checks),
        "monthly_periods": len(monthly_rows),
        "top_region": max(region_rows, key=lambda r: float(r["Sales"]))["Region"],
        "top_category": max(category_rows, key=lambda r: float(r["Sales"]))["Category"],
        "peak_month": max(monthly_rows, key=lambda r: float(r["Sales"]))["Order Month"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Sales Performance Analysis & Reconciliation")
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Optional path to raw Sample Superstore CSV to run full analysis.",
    )
    args = parser.parse_args()

    if args.input is not None and args.input.exists():
        result = analyze_raw_csv(args.input)
        print("Full CSV Analysis Complete")
        for k, v in result["kpis"].items():
            print(f"  {k}: {v:,.4f}" if isinstance(v, float) else f"  {k}: {v:,}")
    else:
        summary = verify_summary_reconciliation(DATA_DIR)
        print("Summary Reconciliation Passed")
        print(f"  Checks passed  : {summary['checks_passed']}/{summary['checks_passed']}")
        print(f"  Monthly periods: {summary['monthly_periods']}")
        print(f"  Top region     : {summary['top_region']}")
        print(f"  Top category   : {summary['top_category']}")
        print(f"  Peak month     : {summary['peak_month']}")


if __name__ == "__main__":
    main()
