-- name: 1. Business summary
SELECT COUNT(DISTINCT order_id)                       AS orders,
       COUNT(*)                                       AS line_items,
       ROUND(SUM(sales), 0)                           AS total_sales,
       ROUND(SUM(profit), 0)                          AS total_profit,
       ROUND(SUM(profit) * 100.0 / SUM(sales), 1)     AS profit_margin_pct
FROM sales;

-- name: 2. Sales and profit by region (JOIN + GROUP BY)
SELECT c.region,
       ROUND(SUM(s.sales), 0)  AS total_sales,
       ROUND(SUM(s.profit), 0) AS total_profit
FROM sales AS s
JOIN customers AS c ON c.customer_id = s.customer_id
GROUP BY c.region
ORDER BY total_sales DESC;

-- name: 3. Profit by sub-category, weakest first (CTE)
WITH sub AS (
    SELECT p.category, p.sub_category,
           SUM(s.sales)  AS sales,
           SUM(s.profit) AS profit
    FROM sales AS s
    JOIN products AS p ON p.product_id = s.product_id
    GROUP BY p.category, p.sub_category
)
SELECT category, sub_category,
       ROUND(sales, 0)  AS sales,
       ROUND(profit, 0) AS profit,
       ROUND(profit * 100.0 / sales, 1) AS margin_pct
FROM sub
ORDER BY profit ASC;

-- name: 4. Top 5 customers by sales
SELECT c.customer_id, c.customer_name, c.segment,
       ROUND(SUM(s.sales), 0) AS total_sales
FROM sales AS s
JOIN customers AS c ON c.customer_id = s.customer_id
GROUP BY c.customer_id
ORDER BY total_sales DESC
LIMIT 5;

-- name: 5. Last 12 months, with growth over the previous month (window function LAG)
WITH monthly AS (
    SELECT strftime('%Y-%m', order_date) AS month,
           SUM(sales) AS sales
    FROM sales
    GROUP BY month
),
with_growth AS (
    SELECT month, sales,
           LAG(sales) OVER (ORDER BY month) AS previous_sales
    FROM monthly
)
SELECT month,
       ROUND(sales, 0) AS sales,
       ROUND((sales - previous_sales) * 100.0 / previous_sales, 1) AS growth_pct
FROM with_growth
ORDER BY month DESC
LIMIT 12;

-- name: 6. Effect of discount on profit (CASE)
SELECT CASE WHEN discount = 0   THEN '0%'
            WHEN discount <= 0.1 THEN '1-10%'
            WHEN discount <= 0.2 THEN '11-20%'
            WHEN discount <= 0.3 THEN '21-30%'
            ELSE 'Over 30%' END AS discount_band,
       COUNT(*)               AS line_items,
       ROUND(SUM(profit), 0)  AS total_profit,
       ROUND(AVG(profit), 0)  AS avg_profit_per_line
FROM sales
GROUP BY discount_band
ORDER BY MIN(discount);

-- name: 7. Top 3 products in each category (RANK with PARTITION BY)
WITH product_profit AS (
    SELECT p.category, p.product_name, SUM(s.profit) AS profit
    FROM sales AS s
    JOIN products AS p ON p.product_id = s.product_id
    GROUP BY p.product_id
),
ranked AS (
    SELECT category, product_name, profit,
           RANK() OVER (PARTITION BY category ORDER BY profit DESC) AS rank_in_category
    FROM product_profit
)
SELECT category, rank_in_category, product_name, ROUND(profit, 0) AS profit
FROM ranked
WHERE rank_in_category <= 3
ORDER BY category, rank_in_category;

-- name: 8. Top 10 loss-making products (HAVING)
SELECT p.product_name, p.sub_category,
       ROUND(SUM(s.profit), 0) AS total_profit
FROM sales AS s
JOIN products AS p ON p.product_id = s.product_id
GROUP BY p.product_id
HAVING SUM(s.profit) < 0
ORDER BY total_profit ASC
LIMIT 10;

-- name: 9. Average order value by customer segment
WITH order_totals AS (
    SELECT order_id, customer_id, SUM(sales) AS order_value
    FROM sales
    GROUP BY order_id
)
SELECT c.segment,
       COUNT(*) AS orders,
       ROUND(AVG(o.order_value), 0) AS avg_order_value
FROM order_totals AS o
JOIN customers AS c ON c.customer_id = o.customer_id
GROUP BY c.segment
ORDER BY avg_order_value DESC;
