import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
from datetime import datetime

# 1. Sample Sales Data Create cheyadam
np.random.seed(42)
dates = pd.date_range(start="2024-01-01", end="2024-12-31", freq="D")
products = ["Laptop", "Mobile", "Tablet", "Headphones", "Smartwatch"]
regions = ["North", "South", "East", "West"]

data = []
for date in dates:
    for _ in range(5):
        product = np.random.choice(products)
        region = np.random.choice(regions)
        qty = np.random.randint(1, 10)
        price = {"Laptop": 65000, "Mobile": 25000, "Tablet": 18000, "Headphones": 2500, "Smartwatch": 8000}[product]
        data.append([date, product, region, qty, price, qty*price])

df = pd.DataFrame(data, columns=["Date", "Product", "Region", "Quantity", "Price", "Sales"])
df.to_csv("sales_data.csv", index=False)
print("Data Created! Total Rows:", len(df))

# 2. KPIs
print("\n--- SALES PERFORMANCE DASHBOARD ---")
print("Total Sales: Rs.", df["Sales"].sum())
print("Total Orders:", len(df))
print("Avg Order Value: Rs.", round(df["Sales"].mean(), 2))
print("\nTop Product:\n", df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(1))
print("\nSales by Region:\n", df.groupby("Region")["Sales"].sum())

# 3. Monthly Sales Chart
df["Month"] = df["Date"].dt.to_period("M").astype(str)
monthly = df.groupby("Month")["Sales"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly["Month"], monthly["Sales"], marker="o", color="#2563eb", linewidth=2)
plt.title("Monthly Sales Performance - 2024")
plt.xlabel("Month")
plt.ylabel("Sales (Rs.)")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("monthly_sales.png")
print("\nGraph saved: monthly_sales.png")

# 4. Interactive Dashboard with Plotly
fig1 = px.bar(df.groupby("Product")["Sales"].sum().reset_index(), x="Product", y="Sales",
              title="Sales by Product", color="Product")
fig1.write_html("sales_by_product.html")

fig2 = px.bar(df.groupby("Region")["Sales"].sum().reset_index(), x="Region", y="Sales",
              title="Sales by Region", color="Region")
fig2.write_html("sales_by_region.html")

fig3 = px.line(monthly, x="Month", y="Sales", title="Monthly Sales Trend", markers=True)
fig3.write_html("monthly_trend.html")

print("Interactive Dashboards saved as HTML files!")
print("DONE! Task 1 Completed")