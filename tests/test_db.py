
import sqlite3

conn = sqlite3.connect("database/company.db")
cursor = conn.cursor()

print("Employees:")
for row in cursor.execute("SELECT * FROM employees"):
    print(row)

print("\nCustomers:")
for row in cursor.execute("SELECT * FROM customers"):
    print(row)

print("\nOrders:")
for row in cursor.execute("SELECT * FROM orders"):
    print(row)

conn.close()