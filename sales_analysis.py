
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================
# SALES DATA ANALYSIS USING PYTHON
# =====================================

# 1. Load dataset
df = pd.read_csv("sales_data.csv")

print("====================================")
print("       SALES DATA ANALYSIS")
print("====================================")

print("\n1. ORIGINAL SALES DATA")
print(df)

# 2. Data cleaning
df = df.drop_duplicates()

df["Quantity"] = df["Quantity"].fillna(0)
df["Price"] = df["Price"].fillna(0)

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

df = df.dropna(subset=["Date"])

# 3. Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\n2. CLEANED SALES DATA")
print(df)

# 4. Monthly sales analysis
df["Month"] = df["Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

print("\n3. MONTHLY SALES")
print(monthly_sales)

# 5. Product performance analysis
product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\n4. PRODUCT-WISE SALES")
print(product_sales)

# 6. City-wise sales analysis
city_sales = df.groupby("City")["Total_Sales"].sum()

print("\n5. CITY-WISE SALES")
print(city_sales)

# 7. Top-selling product
top_product = df.groupby("Product")["Quantity"].sum().idxmax()

print("\n6. TOP SELLING PRODUCT")
print(top_product)

# 8. NumPy statistical analysis
sales_array = np.array(df["Total_Sales"])

print("\n7. SALES STATISTICS")
print("Total Revenue:", np.sum(sales_array))
print("Average Sales:", np.mean(sales_array))
print("Maximum Sales:", np.max(sales_array))
print("Minimum Sales:", np.min(sales_array))

# 9. Monthly sales visualization
monthly_sales.plot(
    kind="bar",
    title="Monthly Sales Analysis",
    color="skyblue"
)

plt.xlabel("Month")
plt.ylabel("Total Sales (Rs.)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

# 10. Product sales visualization
product_sales.plot(
    kind="bar",
    title="Product Performance Analysis",
    color="orange"
)

plt.xlabel("Product")
plt.ylabel("Total Sales (Rs.)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("product_sales.png")
plt.show()

# 11. City-wise sales visualization
city_sales.plot(
    kind="bar",
    title="City-wise Sales Analysis",
    color="green"
)

plt.xlabel("City")
plt.ylabel("Total Sales (Rs.)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("city_sales.png")
plt.show()

# 12. Final result
print("\n====================================")
print("   SALES ANALYSIS COMPLETED!")
print("====================================")

print("Generated Files:")
print("1. monthly_sales.png")
print("2. product_sales.png")
print("3. city_sales.png")

