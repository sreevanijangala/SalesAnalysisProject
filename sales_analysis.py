import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect("sales_project.db")
cursor = conn.cursor()

# Create Customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    gender TEXT
)
""")

# Create Sales table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Sales (
    sale_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product TEXT,
    amount REAL,
    date TEXT,
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id)
)
""")

# Insert sample data
customers = [
    (1, "Amit", 30, "Male"),
    (2, "Priya", 28, "Female"),
    (3, "Rahul", 35, "Male")
]

sales = [
    (101, 1, "Laptop", 75000, "2024-05-10"),
    (102, 2, "Mobile", 25000, "2024-05-11"),
    (103, 3, "Headphones", 3000, "2024-05-12"),
    (104, 1, "Tablet", 20000, "2024-05-13"),
    (105, 2, "Laptop", 80000, "2024-05-14")
]

cursor.executemany("INSERT OR IGNORE INTO Customers VALUES (?, ?, ?, ?)", customers)
cursor.executemany("INSERT OR IGNORE INTO Sales VALUES (?, ?, ?, ?, ?)", sales)

conn.commit()

# Join tables and analyze
df = pd.read_sql_query("""
SELECT c.name, c.age, c.gender, s.product, s.amount, s.date
FROM Sales s
JOIN Customers c ON s.customer_id = c.customer_id
""", conn)

print("Merged Sales Data:")
print(df)

# Export to CSV
df.to_csv("sales_report.csv", index=False)
print("\nCSV Exported as sales_report.csv")

conn.close()