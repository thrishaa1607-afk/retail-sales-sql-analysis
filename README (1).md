# Retail Sales Analysis with SQL

A SQL project that answers business questions about a retail company: which regions and products make money, which lose money, and how discounts affect profit. Written in Python with SQLite, using joins, CTEs and window functions.

> **About the data:** the dataset is **sample data created by `generate_data.py`** (4,000 orders, 9,964 sales lines, 300 customers, 60 products, 2023 to 2025). It is not real company data, and the findings below describe this sample only.

## Business Questions
1. How are sales, profit and profit margin overall?
2. Which regions earn the most?
3. Which product categories make or lose money?
4. Who are the top customers?
5. How do sales change month to month?
6. How do discounts affect profit?
7. What are the best products in each category?
8. Which products lose money?
9. Which customer segment has the highest average order value?

## Database Design
Three tables linked by keys:

| Table | Columns |
|---|---|
| `customers` | customer_id (PK), customer_name, segment, region |
| `products` | product_id (PK), product_name, category, sub_category |
| `sales` | line_id (PK), order_id, order_date, customer_id (FK), product_id (FK), quantity, discount, sales, profit |

## SQL Concepts Used
- `JOIN` across three tables
- `GROUP BY`, `HAVING`, `ORDER BY`, `LIMIT`
- Common table expressions (`WITH`)
- Window functions: `LAG()` and `RANK() OVER (PARTITION BY ...)`
- `CASE` to group discounts into bands
- Date functions with `strftime`

## Files
| File | Purpose |
|---|---|
| `generate_data.py` | Creates the three CSV files |
| `queries.sql` | The 9 SQL queries |
| `analysis.py` | Loads the data into SQLite, runs the queries and prints the results |
| `results.txt` | Output from my run |

## How to Run
1. Keep all the files in one folder.
2. Open `analysis.py` in IDLE and press **F5**, or run `python analysis.py`.
3. The program creates the data and the database, then prints and saves every result.

Python 3 only. No libraries to install.

## Key Findings (from the sample data)
- Total sales were about **Rs 17.2 crore** with a profit of **Rs 1.43 crore**, a margin of **8.3%**.
- **South** was the biggest region, with 37% of sales.
- **Tables lose money:** Rs 26 lakh lost on Rs 1.5 crore of sales (a margin of -17%) while every other sub-category made a profit. Every table product is in the loss-making list.
- **Discounts above 10% hurt profit.** Lines with a 21-30% discount lost about Rs 2,561 each on average, and lines with 0% earned about Rs 3,524.
- **Sales peak from October to December.** November 2025 was 57.5% above October.
- Consumers had the highest average order value (Rs 44,596).

## Recommendations
- Reduce or cap discounts on Tables, which sell at a loss.
- Keep discounts at 10% or below on other products.
- Stock more of the top sellers before the October to December peak.

## Limitations
- The data is made up, so the findings are not about a real business.
- Profit comes from a simple formula (list price x (margin - discount)). Real data would include shipping and other costs.

## Future Improvements
- Run the same queries on a real public dataset
- Build a dashboard in Tableau Public or Google Looker Studio
- Add Python charts with matplotlib
