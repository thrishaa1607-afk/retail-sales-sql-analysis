"""Creates a sample retail dataset (customers.csv, products.csv, sales.csv).

This is practice data made up by a script, not real company data.
The same seed always gives the same files.
"""
import csv
import os
import random
from datetime import date, timedelta

FOLDER = os.path.dirname(os.path.abspath(__file__))

# sub_category: (category, price range in rupees, normal profit margin, max quantity)
SUB_CATEGORIES = {
    "Phones":      ("Technology", (8000, 40000), 0.22, 2),
    "Laptops":     ("Technology", (30000, 90000), 0.15, 2),
    "Accessories": ("Technology", (300, 3000), 0.35, 4),
    "Chairs":      ("Furniture", (3000, 15000), 0.18, 3),
    "Tables":      ("Furniture", (5000, 25000), 0.12, 2),
    "Bookcases":   ("Furniture", (4000, 12000), 0.15, 2),
    "Paper":       ("Office Supplies", (100, 600), 0.40, 5),
    "Binders":     ("Office Supplies", (100, 500), 0.35, 5),
    "Pens":        ("Office Supplies", (50, 300), 0.45, 5),
    "Storage":     ("Office Supplies", (300, 3000), 0.28, 4),
}
FIRST = ["Aarav", "Diya", "Rohan", "Ananya", "Karthik", "Meera", "Arjun", "Sneha",
         "Vikram", "Priya", "Rahul", "Kavya", "Manoj", "Divya", "Suresh", "Lakshmi"]
LAST = ["Sharma", "Reddy", "Nair", "Iyer", "Gowda", "Patel", "Rao", "Kumar",
        "Singh", "Das", "Joshi", "Menon"]
REGIONS = ["South", "South", "West", "North", "East"]
SEGMENTS = ["Consumer", "Consumer", "Corporate", "Home Office"]
# Orders are higher in the last months of the year
MONTH_WEIGHT = [1, 1, 1.2, 1, 1, 1, 1, 1, 1.3, 1.5, 2, 2.2]


def make_files():
    random.seed(42)

    customers = []
    for number in range(1, 301):
        name = f"{random.choice(FIRST)} {random.choice(LAST)}"
        customers.append((f"C{number:03d}", name, random.choice(SEGMENTS), random.choice(REGIONS)))

    products = []
    price_of = {}
    for sub, (category, (low, high), margin, max_qty) in SUB_CATEGORIES.items():
        for model in "ABCDEF":
            product_id = f"P{len(products) + 1:03d}"
            products.append((product_id, f"{sub} Model {model}", category, sub))
            price_of[product_id] = round(random.uniform(low, high), -1)

    start, end = date(2023, 1, 1), date(2025, 12, 31)
    days = [start + timedelta(n) for n in range((end - start).days + 1)]
    weights = [MONTH_WEIGHT[d.month - 1] for d in days]

    sales = []
    line_id = 0
    for order_number in range(1, 4001):
        order_id = f"O{order_number:05d}"
        order_date = random.choices(days, weights)[0].isoformat()
        customer_id = random.choice(customers)[0]
        for _ in range(random.randint(1, 4)):
            product = random.choice(products)
            sub = product[3]
            margin, max_qty = SUB_CATEGORIES[sub][2], SUB_CATEGORIES[sub][3]
            # Tables get big discounts in this sample, so they lose money
            if sub == "Tables":
                discount = random.choice([0.1, 0.2, 0.3, 0.4])
            else:
                discount = random.choice([0, 0, 0, 0, 0, 0.05, 0.1, 0.1, 0.15, 0.2, 0.3])
            quantity = random.randint(1, max_qty)
            list_price = price_of[product[0]] * quantity
            sales_amount = round(list_price * (1 - discount), 2)
            profit = round(list_price * (margin - discount), 2)
            line_id += 1
            sales.append((line_id, order_id, order_date, customer_id, product[0],
                          quantity, discount, sales_amount, profit))

    write("customers.csv", ["customer_id", "customer_name", "segment", "region"], customers)
    write("products.csv", ["product_id", "product_name", "category", "sub_category"], products)
    write("sales.csv", ["line_id", "order_id", "order_date", "customer_id", "product_id",
                        "quantity", "discount", "sales", "profit"], sales)


def write(filename, header, rows):
    with open(os.path.join(FOLDER, filename), "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


if __name__ == "__main__":
    make_files()
    print("Created customers.csv, products.csv and sales.csv")
