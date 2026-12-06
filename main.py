
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv("sales_data.csv")

print("\n--- SALES DATA ---")
print(df)

# 2. Check dataset information
print("\n--- DATA INFORMATION ---")
print(df.info())

# 3. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 4. Remove duplicate records
df = df.drop_duplicates()

# 5. Calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# 6. Calculate business KPIs
total_revenue = df["Revenue"].sum()
total_orders = df["Order_ID"].nunique()
average_order = df["Revenue"].mean()

print("\n--- SALES KPIs ---")
print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Average Order Value:", average_order)

# 7. Product-wise analysis
product_sales = df.groupby("Product")["Revenue"].sum()

print("\n--- PRODUCT-WISE REVENUE ---")
print(product_sales)

# 8. City-wise analysis
city_sales = df.groupby("City")["Revenue"].sum()

print("\n--- CITY-WISE REVENUE ---")
print(city_sales)

# 9. Best-selling product
best_product = df.groupby("Product")["Quantity"].sum().idxmax()

print("\nBest Selling Product:", best_product)

# 10. Create chart
product_sales.plot(kind="bar", title="Product-wise Revenue")

plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("product_sales.png")
plt.show()

# 11. Export cleaned data
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nProject Completed Successfully!")
