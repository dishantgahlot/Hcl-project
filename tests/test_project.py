"""Unit tests for Sales Performance Dashboard project."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from python.sales_analysis import (  # noqa: E402
    DATA_DIR,
    EXPECTED_KPIS,
    read_csv_rows,
    verify_summary_reconciliation,
)
from sql.sqlite_validate import validate_with_summaries  # noqa: E402


class TestSalesPerformanceProject(unittest.TestCase):
    def test_summary_reconciliation(self) -> None:
        summary = verify_summary_reconciliation(DATA_DIR)
        self.assertEqual(summary["top_region"], "West")
        self.assertEqual(summary["top_category"], "Technology")
        self.assertEqual(summary["peak_month"], "2017-11")
        for key, expected in EXPECTED_KPIS.items():
            self.assertAlmostEqual(summary["kpis"][key], expected, places=4)

    def test_data_quality_report_structure(self) -> None:
        fieldnames, rows = read_csv_rows(DATA_DIR / "Data_Quality_Report.csv")
        self.assertEqual(fieldnames, ["Check", "Result", "Notes"])
        self.assertEqual(len(rows), 14)
        checks = {r["Check"]: int(r["Result"]) for r in rows}
        self.assertEqual(checks["Source rows"], 9994)
        self.assertEqual(checks["Columns"], 21)
        self.assertEqual(checks["Missing cells"], 0)
        self.assertEqual(checks["Negative Sales rows"], 0)
        self.assertEqual(checks["Negative Profit rows"], 1871)

    def test_sqlite_validation(self) -> None:
        result = validate_with_summaries(DATA_DIR)
        self.assertAlmostEqual(result["total_sales"], 2297200.86, places=2)
        self.assertAlmostEqual(result["total_profit"], 286397.02, places=2)
        self.assertEqual(result["total_orders"], 5009)
        self.assertEqual(result["units_sold"], 37873)
        self.assertEqual(result["top_region"][0], "West")
        self.assertEqual(result["top_category"][0], "Technology")
        self.assertEqual(result["peak_month"][0], "2017-11")
        self.assertEqual(
            result["top_product"][1],
            "Canon imageCLASS 2200 Advanced Copier",
        )


if __name__ == "__main__":
    unittest.main()
