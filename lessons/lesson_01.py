import pandas as pd
from pathlib import Path

# Load Dataset
df = pd.read_csv("datasets/raw/sales.csv")

# Explore dataset
print("========== DATASET INFORMATION ==========")
print(df.shape)
df.info()

# Calc Revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Business analytics
total_revenue = df["Revenue"].sum()
total_units = df["Quantity"].sum()
average_price = df["Price"].sum()
best_product = df.loc[df["Revenue"].idxmax()]
category_revenue = df.groupby("Category")["Revenue"].sum()

# Display Result
print("\n========== BUSINESS REPORT ==========")
print(f"Total Revenue: PKR {total_revenue:,}")
print(f"Total Units Sold: {total_units}")
print(f"Average Price: PKR {average_price:,.2f}")
print(f"Best Product: {best_product['Product']}")
print(f"Highest Revenue: PKR {best_product['Revenue']:,}")

# Category Report
print(category_revenue)

# Create reports directory
Path("reports").mkdir(exist_ok=True)

# Export Reports
df.to_excel("reports/sales_report.xlsx", index=False)
df.to_csv("reports/sales_report.csv", index=False)

print("\nReports Created Successfully")