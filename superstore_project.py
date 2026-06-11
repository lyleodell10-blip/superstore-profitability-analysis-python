import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("superstore.csv", encoding="latin1")

# -----------------------------
# 1. Company KPIs
# -----------------------------
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
profit_margin = (total_profit / total_sales) * 100

print("SUPERSTORE PROFITABILITY ANALYSIS")
print("-" * 40)
print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")

# -----------------------------
# 2. Category Summary
# -----------------------------
category_summary = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum"
})

category_summary["Profit Margin %"] = (
    category_summary["Profit"] / category_summary["Sales"]
) * 100

category_summary = category_summary.sort_values("Profit", ascending=False)

print("\nCATEGORY SUMMARY")
print("-" * 40)
print(category_summary)

category_summary.to_csv("category_summary.csv")

# -----------------------------
# 3. State Summary
# -----------------------------
state_summary = df.groupby("State").agg({
    "Sales": "sum",
    "Profit": "sum"
})

state_summary["Profit Margin %"] = (
    state_summary["Profit"] / state_summary["Sales"]
) * 100

state_summary = state_summary.sort_values("Profit")

print("\nBOTTOM 10 STATES BY PROFIT")
print("-" * 40)
print(state_summary.head(10))

state_summary.to_csv("state_summary.csv")

# -----------------------------
# 4. Chart: Bottom 10 States
# -----------------------------
bottom_10_states = state_summary.head(10)

bottom_10_states["Profit"].plot(kind="barh")

plt.title("Bottom 10 States by Profit")
plt.xlabel("Profit")
plt.ylabel("State")
plt.tight_layout()
plt.savefig("bottom_10_states_profit.png")

print("\nFiles saved:")
print("category_summary.csv")
print("state_summary.csv")
print("bottom_10_states_profit.png")

# -----------------------------
# 5. Top 10 States by Profit
# -----------------------------

top_states = (
    df.groupby("State")["Profit"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 STATES BY PROFIT")
print("-" * 40)
print(top_states)

top_states.plot(kind="barh")

plt.title("Top 10 States by Profit")
plt.xlabel("Profit")
plt.ylabel("State")

plt.tight_layout()

plt.savefig("top_10_states_profit.png")

plt.close()

top_states = (
    df.groupby("State")["Profit"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

top_states.plot(kind="barh")
plt.title("Top 10 States by Profit")
plt.tight_layout()
plt.savefig("top_10_states_profit.png")

plt.figure(figsize=(8,6))

plt.scatter(
    df["Discount"],
    df["Profit"]
)

plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")

plt.savefig("discount_vs_profit.png")

category_summary.plot(
    kind="bar",
    y=["Sales","Profit"]
)

plt.title("Sales vs Profit by Category")
plt.tight_layout()

plt.savefig("sales_vs_profit_category.png")

worst_products = (
    df.groupby("Product Name")
      .agg({
          "Sales":"sum",
          "Profit":"sum"
      })
      .sort_values("Profit")
      .head(20)
)

top_customers = (
    df.groupby("Customer Name")
      ["Profit"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

# -----------------------------
# California Contribution
# -----------------------------

california_profit = (
    df[df["State"] == "California"]["Profit"]
    .sum()
)

california_percent = (
    california_profit / total_profit
) * 100

print("\nCALIFORNIA CONTRIBUTION")
print("-" * 40)
print(f"California Profit: ${california_profit:,.2f}")
print(f"Percent of Company Profit: {california_percent:.2f}%")