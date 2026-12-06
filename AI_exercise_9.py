import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("experiment_9_retail_sales.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Calculate revenue
df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]

print("----- RETAIL SALES DATASET -----")
print(df.head())

# Total sales
print("\nTotal Units Sold:", df["Units_Sold"].sum())
print("Total Revenue: Rs.", df["Revenue"].sum())

# Monthly revenue
monthly_sales = df.groupby(
    df["Date"].dt.to_period("M")
)["Revenue"].sum()

print("\n----- MONTHLY REVENUE -----")
print(monthly_sales)

# Category-wise revenue
category_sales = df.groupby("Category")["Revenue"].sum()

print("\n----- CATEGORY-WISE REVENUE -----")
print(category_sales)

# Region-wise revenue
region_sales = df.groupby("Region")["Revenue"].sum()

print("\n----- REGION-WISE REVENUE -----")
print(region_sales)

# Chart 1: Monthly revenue line chart
plt.figure(figsize=(9, 5))
plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o",
    linewidth=2
)
plt.title("Monthly Retail Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.grid(True)
plt.tight_layout()
plt.show()

# Chart 2: Category-wise bar chart
plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar", edgecolor="black")
plt.title("Category-wise Revenue Comparison")
plt.xlabel("Product Category")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.tight_layout()
plt.show()

# Chart 3: Region-wise pie chart
plt.figure(figsize=(7, 7))
plt.pie(
    region_sales,
    labels=region_sales.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Region-wise Revenue Distribution")
plt.tight_layout()
plt.show()

# Chart 4: Units sold vs revenue
plt.figure(figsize=(8, 5))
plt.scatter(df["Units_Sold"], df["Revenue"])
plt.title("Units Sold vs Revenue")
plt.xlabel("Units Sold")
plt.ylabel("Revenue (Rs.)")
plt.grid(True)
plt.tight_layout()
plt.show()

print("\nData Visualization Completed Successfully!")