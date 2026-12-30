"""Loads the CSV files into a SQLite database and runs the queries in queries.sql."""
import csv
import os
import sqlite3

import generate_data

FOLDER = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(FOLDER, "sales.db")

SCHEMA = """
CREATE TABLE customers (
    customer_id   TEXT PRIMARY KEY,
    customer_name TEXT,
    segment       TEXT,
    region        TEXT
);
CREATE TABLE products (
    product_id   TEXT PRIMARY KEY,
    product_name TEXT,
    category     TEXT,
    sub_category TEXT
);
CREATE TABLE sales (
    line_id     INTEGER PRIMARY KEY,
    order_id    TEXT,
    order_date  TEXT,
    customer_id TEXT REFERENCES customers(customer_id),
    product_id  TEXT REFERENCES products(product_id),
    quantity    INTEGER,
    discount    REAL,
    sales       REAL,
    profit      REAL
);
"""


def read_csv(filename):
    with open(os.path.join(FOLDER, filename), newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)  # skip the header row
        return list(reader)


def build_database():
    if not os.path.exists(os.path.join(FOLDER, "sales.csv")):
        generate_data.make_files()
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
    db = sqlite3.connect(DB_FILE)
    db.executescript(SCHEMA)
    db.executemany("INSERT INTO customers VALUES (?, ?, ?, ?)", read_csv("customers.csv"))
    db.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", read_csv("products.csv"))
    db.executemany("INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", read_csv("sales.csv"))
    db.commit()
    return db


def load_queries():
    """Split queries.sql into (title, sql) pairs."""
    queries, title, lines = [], None, []
    with open(os.path.join(FOLDER, "queries.sql"), encoding="utf-8") as file:
        for line in file:
            if line.startswith("-- name:"):
                if title:
                    queries.append((title, "".join(lines)))
                title, lines = line[len("-- name:"):].strip(), []
            else:
                lines.append(line)
    queries.append((title, "".join(lines)))
    return queries


def format_table(columns, rows):
    cells = [[str(value) for value in row] for row in rows]
    widths = [max(len(columns[i]), *(len(r[i]) for r in cells)) for i in range(len(columns))]
    lines = ["  ".join(name.ljust(widths[i]) for i, name in enumerate(columns))]
    lines.append("  ".join("-" * width for width in widths))
    for row in cells:
        lines.append("  ".join(value.ljust(widths[i]) for i, value in enumerate(row)))
    return "\n".join(lines)


def main():
    db = build_database()
    report = []
    for title, sql in load_queries():
        cursor = db.execute(sql)
        columns = [item[0] for item in cursor.description]
        report.append(f"{title}\n{format_table(columns, cursor.fetchall())}\n")
    text = "\n".join(report)
    print(text)
    with open(os.path.join(FOLDER, "results.txt"), "w", encoding="utf-8") as file:
        file.write(text)
    print("Saved to results.txt")


main()
