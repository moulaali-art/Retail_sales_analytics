
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("sales.db")

# Read cleaned dataset
df = pd.read_csv("data/cleaned_sales_data.csv")

# Store data in SQL table
df.to_sql(
    "sales",
    conn,
    if_exists="replace",
    index=False
)

print("Data successfully stored in SQL database!")

# Check total records
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM sales")

result = cursor.fetchone()

print("Total sales records:", result[0])

# Display first 5 records
cursor.execute("SELECT * FROM sales LIMIT 5")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()
