
import pandas as pd

# Step 1: Load the dataset
df = pd.read_csv("data/sales_data.csv")

print("Original Dataset:")
print(df.head())

# Step 2: Check dataset information
print("\nDataset Information:")
print(df.info())

# Step 3: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 4: Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Step 5: Remove duplicates
df = df.drop_duplicates()

# Step 6: Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

# Step 7: Check invalid quantities
df = df[df["quantity"] > 0]

# Step 8: Save cleaned dataset
df.to_csv("data/cleaned_sales_data.csv", index=False)

print("\nData Cleaning Completed!")
print("Total Records:", len(df))
