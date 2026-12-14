-- ============================================================================
-- HCL Career Shaper – Project 1: Sales Performance Dashboard
-- Oracle SQL Analytical Queries (KPIs, Joins, GROUP BY, DENSE_RANK, View)
-- ============================================================================

-- 1. Executive KPI Summary
SELECT
    ROUND(SUM(sales), 2)                                          AS total_sales,
    ROUND(SUM(profit), 2)                                         AS total_profit,
    COUNT(DISTINCT order_id)                                      AS total_orders,
    SUM(quantity)                                                 AS units_sold,
    ROUND(SUM(sales) / NULLIF(COUNT(DISTINCT order_id), 0), 2)    AS average_order_value,
    ROUND(SUM(profit) / NULLIF(SUM(sales), 0), 4)                 AS profit_margin
FROM superstore_sales;

-- 2. Sales & Profit by Region (GROUP BY)
SELECT
    region,
    ROUND(SUM(sales), 2)     AS total_sales,
    ROUND(SUM(profit), 2)    AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders
FROM superstore_sales
GROUP BY region
ORDER BY total_sales DESC;

-- 3. Sales, Profit & Quantity by Category (JOIN + GROUP BY)
SELECT
    p.category,
    ROUND(SUM(s.sales), 2)  AS total_sales,
    ROUND(SUM(s.profit), 2) AS total_profit,
    SUM(s.quantity)         AS total_quantity
FROM superstore_sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY total_sales DESC;

-- 4. Sub-Category Profitability (Identifies loss-making Tables sub-category)
SELECT
    p.category,
    p.sub_category,
    ROUND(SUM(s.sales), 2)  AS total_sales,
    ROUND(SUM(s.profit), 2) AS total_profit,
    SUM(s.quantity)         AS total_quantity
FROM superstore_sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY p.category, p.sub_category
ORDER BY total_profit ASC;

-- 5. Segment Performance (JOIN + GROUP BY)
SELECT
    c.segment,
    ROUND(SUM(s.sales), 2)     AS total_sales,
    ROUND(SUM(s.profit), 2)    AS total_profit,
    COUNT(DISTINCT s.order_id) AS total_orders
FROM superstore_sales s
JOIN customers c ON s.customer_id = c.customer_id
GROUP BY c.segment
ORDER BY total_sales DESC;

-- 6. Top 10 Products by Sales using DENSE_RANK Window Function
WITH product_totals AS (
    SELECT
        p.product_name,
        p.category,
        p.sub_category,
        ROUND(SUM(s.sales), 4)  AS total_sales,
        ROUND(SUM(s.profit), 4) AS total_profit,
        SUM(s.quantity)         AS total_quantity
    FROM superstore_sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY p.product_name, p.category, p.sub_category
),
ranked_products AS (
    SELECT
        DENSE_RANK() OVER (ORDER BY total_sales DESC) AS sales_rank,
        product_name,
        category,
        sub_category,
        total_sales,
        total_profit,
        total_quantity
    FROM product_totals
)
SELECT
    sales_rank,
    product_name,
    category,
    sub_category,
    ROUND(total_sales, 2)  AS total_sales,
    ROUND(total_profit, 2) AS total_profit,
    total_quantity
FROM ranked_products
WHERE sales_rank <= 10
ORDER BY sales_rank, product_name;

-- 7. Monthly Sales & Peak Month Query using View
SELECT
    order_month,
    ROUND(total_sales, 2)  AS total_sales,
    ROUND(total_profit, 2) AS total_profit,
    total_orders
FROM v_monthly_sales
ORDER BY order_month;

SELECT
    order_month AS peak_month,
    ROUND(total_sales, 2) AS peak_sales
FROM v_monthly_sales
ORDER BY total_sales DESC
FETCH FIRST 1 ROW ONLY;

-- 8. Loss-Making Transactions Count (1,871 rows retained in analysis)
SELECT
    COUNT(*)                AS negative_profit_rows,
    ROUND(SUM(sales), 2)    AS loss_orders_sales,
    ROUND(SUM(profit), 2)   AS total_loss
FROM superstore_sales
WHERE profit < 0;
