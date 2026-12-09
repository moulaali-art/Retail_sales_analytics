
import sqlite3

# Connect to database
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

# 1. Total Revenue
cursor.execute("""
SELECT SUM(revenue)
FROM sales
""")

print("Total Revenue:", cursor.fetchone()[0])


# 2. Total Profit
cursor.execute("""
SELECT SUM(profit)
FROM sales
""")

print("Total Profit:", cursor.fetchone()[0])


# 3. Total Orders
cursor.execute("""
SELECT COUNT(*)
FROM sales
""")

print("Total Orders:", cursor.fetchone()[0])


# 4. Best Selling Products by Revenue
cursor.execute("""
SELECT product, SUM(revenue) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC
""")

print("\nProduct Performance:")

for row in cursor.fetchall():
    print(row)


# 5. Region-wise Sales
cursor.execute("""
SELECT region, SUM(revenue) AS total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC
""")

print("\nRegion-wise Sales:")

for row in cursor.fetchall():
    print(row)


# 6. Monthly Sales
cursor.execute("""
SELECT strftime('%Y-%m', order_date),
SUM(revenue)
FROM sales
GROUP BY strftime('%Y-%m', order_date)
ORDER BY 1
""")

print("\nMonthly Sales:")

for row in cursor.fetchall():
    print(row)

conn.close()
