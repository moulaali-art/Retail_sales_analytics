
import pandas as pd
import random
from datetime import datetime, timedelta

# Make results reproducible
random.seed(42)

# Product information
products = {
    "Laptop": (50000, 40000, "Electronics"),
    "Mobile": (20000, 15000, "Electronics"),
    "Headphones": (2000, 1200, "Accessories"),
    "Keyboard": (1500, 900, "Accessories"),
    "T-Shirt": (800, 400, "Clothing"),
    "Shoes": (2500, 1500, "Clothing"),
    "Watch": (3000, 1800, "Accessories"),
    "Tablet": (25000, 19000, "Electronics")
}

regions = ["Hyderabad", "Bangalore", "Chennai", "Mumbai", "Delhi"]

data = []

start_date = datetime(2025, 1, 1)

# Generate 1000 sales records
for i in range(1, 1001):

    product = random.choice(list(products.keys()))

    selling_price, cost_price, category = products[product]

    quantity = random.randint(1, 5)

    order_date = start_date + timedelta(
        days=random.randint(0, 364)
    )

    revenue = selling_price * quantity
    total_cost = cost_price * quantity
    profit = revenue - total_cost

    data.append({
        "order_id": f"ORD{i:04d}",
        "order_date": order_date.date(),
        "customer_id": f"CUST{random.randint(1, 200):03d}",
        "product": product,
        "category": category,
        "quantity": quantity,
        "unit_price": selling_price,
        "total_cost": total_cost,
        "revenue": revenue,
        "profit": profit,
        "region": random.choice(regions)
    })

# Convert to DataFrame
df = pd.DataFrame(data)

# Save dataset
df.to_csv("data/sales_data.csv", index=False)

print("Dataset generated successfully!")
print("Total records:", len(df))
print(df.head())
