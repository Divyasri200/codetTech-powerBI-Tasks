import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

# 1. E-Commerce Data
np.random.seed(20)
dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
categories = ["Fashion", "Electronics", "Home", "Beauty", "Sports"]
payments = ["UPI", "Card", "Cash on Delivery", "Net Banking"]
cities = ["Hyderabad", "Mumbai", "Delhi", "Bangalore", "Chennai"]

data = []
for _ in range(2000):
    cat = np.random.choice(categories)
    pay = np.random.choice(payments)
    city = np.random.choice(cities)
    amount = np.random.randint(200, 15000)
    qty = np.random.randint(1, 5)
    rating = np.random.randint(1, 6)
    date = np.random.choice(dates)
    data.append([date, cat, pay, city, amount, qty, rating])

df = pd.DataFrame(data, columns=["Date", "Category", "Payment", "City", "Amount", "Quantity", "Rating"])
df.to_csv("ecommerce_data.csv", index=False)

print("--- E-COMMERCE INSIGHTS DASHBOARD ---")
print("Total Orders:", len(df))
print("Total Revenue: Rs.", df["Amount"].sum())
print("Avg Order Value: Rs.", round(df["Amount"].mean(), 2))
print("Avg Rating:", round(df["Rating"].mean(), 2))
print("\nTop Category by Revenue:\n", df.groupby("Category")["Amount"].sum().sort_values(ascending=False))
print("\nPayment Method Share:\n", df["Payment"].value_counts())
print("\nTop City:\n", df.groupby("City")["Amount"].sum().sort_values(ascending=False).head(1))

# 2. Revenue by Category Chart
cat_rev = df.groupby("Category")["Amount"].sum().reset_index()
plt.figure(figsize=(9, 5))
plt.bar(cat_rev["Category"], cat_rev["Amount"], color="#8b5cf6")
plt.title("Revenue by Category")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig("revenue_by_category.png")
print("\nGraph saved: revenue_by_category.png")

# 3. Payment Methods Pie
pay_count = df["Payment"].value_counts()
plt.figure(figsize=(7, 7))
plt.pie(pay_count.values, labels=pay_count.index, autopct="%1.1f%%", colors=["#2563eb", "#f59e0b", "#10b981", "#ef4444"])
plt.title("Payment Method Share")
plt.savefig("payment_share.png")
print("Graph saved: payment_share.png")

# 4. Monthly Revenue
df["Month"] = pd.to_datetime(df["Date"]).dt.to_period("M").astype(str)
monthly = df.groupby("Month")["Amount"].sum().reset_index()

fig1 = px.bar(cat_rev, x="Category", y="Amount", title="Revenue by Category", color="Category")
fig1.write_html("ecom_by_category.html")

fig2 = px.pie(df, names="Payment", title="Payment Method Share")
fig2.write_html("ecom_payment.html")

fig3 = px.line(monthly, x="Month", y="Amount", title="Monthly Revenue Trend", markers=True)
fig3.write_html("ecom_monthly.html")

fig4 = px.bar(df.groupby("City")["Amount"].sum().reset_index(), x="City", y="Amount", title="Revenue by City", color="City")
fig4.write_html("ecom_by_city.html")

print("\nInteractive Dashboards saved!")
print("DONE! Task 3 Completed")