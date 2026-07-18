import sqlite3

conn = sqlite3.connect("database/company.db")
cursor = conn.cursor()

# Clear old data
cursor.execute("DELETE FROM employees")
cursor.execute("DELETE FROM customers")
cursor.execute("DELETE FROM orders")

# Employees
employees = [
    (1, "Alice", "HR", 60000, "Bangalore"),
    (2, "Bob", "IT", 85000, "Hyderabad"),
    (3, "Charlie", "Finance", 75000, "Chennai"),
    (4, "David", "IT", 95000, "Bangalore"),
    (5, "Eva", "Marketing", 65000, "Mumbai"),
    (6, "Frank", "HR", 58000, "Delhi"),
    (7, "Grace", "Finance", 72000, "Bangalore"),
    (8, "Henry", "IT", 88000, "Pune"),
    (9, "Ivy", "Marketing", 69000, "Hyderabad"),
    (10, "Jack", "Sales", 71000, "Chennai"),
]

cursor.executemany(
    "INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
    employees
)

# Customers
customers = [
    (1, "Rahul", "Bangalore"),
    (2, "Priya", "Hyderabad"),
    (3, "Amit", "Chennai"),
    (4, "Sneha", "Mumbai"),
    (5, "Arjun", "Delhi"),
]

cursor.executemany(
    "INSERT INTO customers VALUES (?, ?, ?)",
    customers
)

# Orders
orders = [
    (1, 1, 1200, "2026-01-10"),
    (2, 2, 2500, "2026-01-15"),
    (3, 1, 1800, "2026-02-05"),
    (4, 3, 3200, "2026-02-20"),
    (5, 4, 4500, "2026-03-01"),
    (6, 5, 1500, "2026-03-08"),
    (7, 2, 2800, "2026-03-20"),
    (8, 3, 3500, "2026-04-02"),
    (9, 1, 2200, "2026-04-10"),
    (10, 5, 4000, "2026-04-18"),
]

cursor.executemany(
    "INSERT INTO orders VALUES (?, ?, ?, ?)",
    orders
)

conn.commit()
conn.close()

print("✅ Sample data inserted successfully!")