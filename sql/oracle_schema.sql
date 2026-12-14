-- ============================================================================
-- HCL Career Shaper – Project 1: Sales Performance Dashboard
-- Oracle SQL Schema (DDL): Core Fact & Dimension Tables + Monthly Sales View
-- ============================================================================

-- 1. Customers Dimension Table
CREATE TABLE customers (
    customer_id   VARCHAR2(20)  PRIMARY KEY,
    customer_name VARCHAR2(100) NOT NULL,
    segment       VARCHAR2(50)  NOT NULL
);

-- 2. Products Dimension Table
CREATE TABLE products (
    product_id    VARCHAR2(30)  PRIMARY KEY,
    product_name  VARCHAR2(200) NOT NULL,
    category      VARCHAR2(50)  NOT NULL,
    sub_category  VARCHAR2(50)  NOT NULL
);

-- 3. Superstore Sales Fact Table (9,994 rows in Sample Superstore)
CREATE TABLE superstore_sales (
    row_id        NUMBER(10)    PRIMARY KEY,
    order_id      VARCHAR2(30)  NOT NULL,
    order_date    DATE          NOT NULL,
    ship_date     DATE          NOT NULL,
    ship_mode     VARCHAR2(50)  NOT NULL,
    customer_id   VARCHAR2(20)  NOT NULL,
    country       VARCHAR2(50)  NOT NULL,
    city          VARCHAR2(100) NOT NULL,
    state         VARCHAR2(100) NOT NULL,
    postal_code   VARCHAR2(20),
    region        VARCHAR2(30)  NOT NULL,
    product_id    VARCHAR2(30)  NOT NULL,
    sales         NUMBER(12, 4) NOT NULL,
    quantity      NUMBER(10)    NOT NULL,
    discount      NUMBER(5, 4)  NOT NULL,
    profit        NUMBER(12, 4) NOT NULL,
    CONSTRAINT fk_sales_customer FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    CONSTRAINT fk_sales_product  FOREIGN KEY (product_id)  REFERENCES products(product_id),
    CONSTRAINT chk_ship_after_order CHECK (ship_date >= order_date),
    CONSTRAINT chk_non_negative_sales CHECK (sales >= 0)
);

-- 4. Monthly Sales & Profit View
CREATE OR REPLACE VIEW v_monthly_sales AS
SELECT
    TO_CHAR(order_date, 'YYYY-MM') AS order_month,
    ROUND(SUM(sales), 4)           AS total_sales,
    ROUND(SUM(profit), 4)          AS total_profit,
    COUNT(DISTINCT order_id)       AS total_orders,
    SUM(quantity)                  AS units_sold
FROM superstore_sales
GROUP BY TO_CHAR(order_date, 'YYYY-MM');
