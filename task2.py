import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

np.random.seed(10)
products = ["Laptop", "Mobile", "Tablet", "Headphones", "Smartwatch", "Keyboard", "Mouse", "Monitor", "Charger", "Speaker"]
categories = ["Electronics", "Electronics", "Electronics", "Accessories", "Accessories", "Accessories", "Accessories", "Electronics", "Accessories", "Accessories"]
warehouses = ["Hyderabad", "Mumbai", "Delhi", "Chennai"]

data = []
for i, prod in enumerate(products):
    for wh in warehouses:
        stock = np.random.randint(0, 200)
        reorder = 50
        price = np.random.randint(500, 65000)
        data.append([prod, categories[i], wh, stock, reorder, price, stock*price])

df = pd.DataFrame(data, columns=["Product", "Category", "Warehouse", "Stock", "Reorder_Level", "Price", "Stock_Value"])
df.to_csv("inventory_data.csv", index=False)

print("--- INVENTORY MANAGEMENT DASHBOARD ---")
print("Total Products:", df["Product"].nunique())
print("Total Stock Units:", df["Stock"].sum())
print("Total Stock Value: Rs.", df["Stock_Value"].sum())

low = df[df["Stock"] < df["Reorder_Level"]]
print("\nLOW STOCK ALERT! Reorder Needed:")
print(low[["Product", "Warehouse", "Stock", "Reorder_Level"]].to_string(index=False))
print("\nLow Stock Items Count:", len(low))

stock_prod = df.groupby("Product")["Stock"].sum().reset_index()
plt.figure(figsize=(10, 5))
plt.bar(stock_prod["Product"], stock_prod["Stock"], color="#f59e0b")
plt.title("Current Stock by Product")
plt.xlabel("Product")
plt.ylabel("Stock Units")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("stock_by_product.png")
print("\nGraph saved: stock_by_product.png")

stock_wh = df.groupby("Warehouse")["Stock_Value"].sum().reset_index()
plt.figure(figsize=(8, 5))
plt.bar(stock_wh["Warehouse"], stock_wh["Stock_Value"], color="#10b981")
plt.title("Stock Value by Warehouse")
plt.xlabel("Warehouse")
plt.ylabel("Value (Rs.)")
plt.tight_layout()
plt.savefig("stock_by_warehouse.png")
print("Graph saved: stock_by_warehouse.png")

fig1 = px.bar(stock_prod, x="Product", y="Stock", title="Stock by Product", color="Product")
fig1.write_html("inventory_by_product.html")

fig2 = px.bar(df, x="Product", y="Stock", color="Warehouse", title="Stock by Product & Warehouse", barmode="group")
fig2.write_html("inventory_by_warehouse.html")

fig3 = px.treemap(df, path=["Category", "Product"], values="Stock_Value", title="Inventory Value Treemap")
fig3.write_html("inventory_treemap.html")

print("\nInteractive Dashboards saved!")
print("DONE! Task 2 Completed")