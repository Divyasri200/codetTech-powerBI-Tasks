import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

# 1. Website Traffic Data
np.random.seed(30)
dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
sources = ["Organic Search", "Social Media", "Direct", "Email", "Paid Ads"]
pages = ["/home", "/products", "/blog", "/about", "/contact", "/checkout"]
devices = ["Mobile", "Desktop", "Tablet"]

data = []
for date in dates:
    for _ in range(10):
        src = np.random.choice(sources)
        page = np.random.choice(pages)
        dev = np.random.choice(devices)
        visitors = np.random.randint(50, 500)
        bounce = np.random.randint(20, 80)
        session = np.random.randint(1, 10)
        conv = np.random.randint(0, 30)
        data.append([date, src, page, dev, visitors, bounce, session, conv])

df = pd.DataFrame(data, columns=["Date", "Source", "Page", "Device", "Visitors", "Bounce_Rate", "Session_Min", "Conversions"])
df.to_csv("website_traffic.csv", index=False)

print("--- WEBSITE TRAFFIC ANALYSIS DASHBOARD ---")
print("Total Visitors:", df["Visitors"].sum())
print("Total Conversions:", df["Conversions"].sum())
print("Conversion Rate: ", round(df["Conversions"].sum()/df["Visitors"].sum()*100, 2), "%")
print("Avg Bounce Rate:", round(df["Bounce_Rate"].mean(), 2), "%")
print("Avg Session Duration:", round(df["Session_Min"].mean(), 2), "mins")
print("\nTop Traffic Source:\n", df.groupby("Source")["Visitors"].sum().sort_values(ascending=False))
print("\nTop Page:\n", df.groupby("Page")["Visitors"].sum().sort_values(ascending=False))
print("\nVisitors by Device:\n", df.groupby("Device")["Visitors"].sum())

# 2. Visitors by Source Chart
src = df.groupby("Source")["Visitors"].sum().reset_index()
plt.figure(figsize=(9, 5))
plt.bar(src["Source"], src["Visitors"], color="#06b6d4")
plt.title("Visitors by Traffic Source")
plt.ylabel("Visitors")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("visitors_by_source.png")
print("\nGraph saved: visitors_by_source.png")

# 3. Device Share Pie
dev = df.groupby("Device")["Visitors"].sum()
plt.figure(figsize=(7, 7))
plt.pie(dev.values, labels=dev.index, autopct="%1.1f%%", colors=["#2563eb", "#f59e0b", "#10b981"])
plt.title("Visitors by Device")
plt.savefig("visitors_by_device.png")
print("Graph saved: visitors_by_device.png")

# 4. Monthly Trend
df["Month"] = pd.to_datetime(df["Date"]).dt.to_period("M").astype(str)
monthly = df.groupby("Month")[["Visitors", "Conversions"]].sum().reset_index()

fig1 = px.bar(src, x="Source", y="Visitors", title="Visitors by Source", color="Source")
fig1.write_html("traffic_by_source.html")

fig2 = px.pie(df, names="Device", values="Visitors", title="Visitors by Device")
fig2.write_html("traffic_by_device.html")

fig3 = px.line(monthly, x="Month", y="Visitors", title="Monthly Visitors Trend", markers=True)
fig3.write_html("traffic_monthly.html")

fig4 = px.bar(df.groupby("Page")["Visitors"].sum().reset_index(), x="Page", y="Visitors", title="Visitors by Page", color="Page")
fig4.write_html("traffic_by_page.html")

print("\nInteractive Dashboards saved!")
print("DONE! Task 4 Completed")
print("ALL 4 TASKS COMPLETED!")