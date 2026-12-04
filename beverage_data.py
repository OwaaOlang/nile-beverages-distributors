import pandas as pd

df = pd.read_excel("beverage_distribution_sep_nov_2026.xlsx")
print(df.shape)
print(df.head())
print(df.isna().sum())

def audit(df):
    print("Fully blank rows: ", df.isna().all(axis=1).sum())
    print("Duplicate rows: ", df.dropna(how="all").duplicated().sum())
    print("Missing district: ", df["District"].isna().sum())
    print("District spellings: ", df["District"].unique())
    print("Price stored as text:", df["Unit_Price_UGX"].apply(lambda v: isinstance(v, str)).sum())
    print("Negative quantities:", (pd.to_numeric(df["Qty_Crates"], errors="coerce") < 0).sum())

audit(df)

# Step 3: Clean District
df["District"] = df["District"].astype(str).str.strip().str.lower()

district_map = {
    "gulu": "Gulu",
    "jinja": "Jinja",
    "masaka": "Masaka",
    "mukono": "Mukono",
    "lira": "Lira",
    "mkn": "Mukono",
    "mbarara": "Mbarara",
    "kampala": "Kampala",
    "kla": "Kampala",
    "mbale": "Mbale",
    "wak": "Wakiso",
    "wakiso": "Wakiso",
    "entebbe": "Entebbe",
}

df["District"] = df["District"].replace(district_map)

# Same for Product - lowercase problem
df["Product"] = df["Product"].astype(str).str.strip().str.title()

# Create Revenue - you don't have it yet
df["Revenue_UGX"] = df["Qty_Crates"] * df["Unit_Price_UGX"]

# Check it worked
print(df["District"].unique())
print(df["Product"].unique())
print("Total Revenue:", df["Revenue_UGX"].sum())

# Step 4: Validate
print("Rows:", len(df))
print("Orders:", df["Order_No"].nunique())
print("Customers:", df["Customer"].nunique())
print("Date range:", df["Order_Date"].min().date(), "to", df["Order_Date"].max().date())
print(f"Net revenue: UGX {df['Revenue_UGX'].sum():,.0f}")
print("Districts:", sorted(df["District"].unique()))

# This line is the guard - if there are duplicate Order_Nos, it will stop and shout
assert df["Order_No"].is_unique, "Duplicate order numbers remain"

# Save your clean file
import os
os.makedirs("data/clean", exist_ok=True)
df.to_csv("data/clean/beverage_orders_clean.csv", index=False)
print("Rows:", len(df))
print("Orders:", df["Order_No"].nunique())
print("Customers:", df["Customer"].nunique())
print("Date range:", df["Order_Date"].min().date(), "to", df["Order_Date"].max().date())
print(f"Net revenue: UGX {df['Revenue_UGX'].sum():,.0f}")
print("Districts:", sorted(df["District"].unique()))

# This line is the guard - if there are duplicate Order_Nos, it will stop and shout
assert df["Order_No"].is_unique, "Duplicate order numbers remain"

# Save your clean file
df.to_csv("data/clean/beverage_orders_clean.csv", index=False)

import matplotlib.pyplot as plt

# Make sure Month exists
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.strftime("%b")

# 1. Revenue by Month
monthly = df.groupby("Month")["Revenue_UGX"].sum().reindex(["Sep", "Oct", "Nov"])
monthly.plot(kind="bar", title="Revenue by Month (UGX)")
plt.ylabel("Revenue UGX")
plt.tight_layout()
plt.show()

# 2. Revenue by District - Top 10
df.groupby("District")["Revenue_UGX"].sum().sort_values().plot(
    kind="barh", title="Revenue by District (UGX)")
plt.tight_layout()
plt.show()

# 3. Revenue by Product - Top 10
df.groupby("Product")["Revenue_UGX"].sum().sort_values().plot(
    kind="barh", title="Revenue by Product (UGX)")
plt.tight_layout()
plt.show()

# Who stopped buying in Nov?
monthly = df.pivot_table(index="Customer", columns="Month", values="Revenue_UGX", aggfunc="sum").fillna(0)

# Make sure all months exist even if a customer has 0
for m in ["Sep", "Oct", "Nov"]:
    if m not in monthly.columns:
        monthly[m] = 0

# At risk = bought in Oct but bought 0 in Nov
at_risk = monthly[(monthly["Oct"] > 0) & (monthly["Nov"] == 0)].copy()
at_risk = at_risk.sort_values("Oct", ascending=False)

risk_value = at_risk["Oct"].sum() - at_risk["Nov"].sum()

print(f"Customers at risk: {len(at_risk)} of {len(monthly)}")
print(f"October revenue from them: UGX {at_risk['Oct'].sum():,.0f}")
print(f"Monthly revenue lost if none return: UGX {risk_value:,.0f}")
print(at_risk.head(10))

# Add last order date + main district for the call list
last = df.groupby("Customer")["Order_Date"].max().dt.date.rename("last_order")
district = df.groupby("Customer")["District"].agg(lambda s: s.mode()[0])
export = at_risk.join([last, district]).reset_index()
export.to_excel("at_risk_customers.xlsx", index=False)
print("Saved: at_risk_customers.xlsx")

print(monthly.head(20))

# --- Biggest Droppers: Oct -> Nov ---
monthly["Drop_%"] = (monthly["Oct"] - monthly["Nov"]) / monthly["Oct"] * 100
monthly["Lost_UGX"] = monthly["Oct"] - monthly["Nov"]

droppers = monthly.sort_values("Drop_%", ascending=False).head(10)

print("\nTop 10 Biggest Droppers (Oct -> Nov):")
print(droppers[["Oct", "Nov", "Drop_%", "Lost_UGX"]])

droppers.to_excel("droppers_oct_to_nov.xlsx")
print("\nSaved: droppers_oct_to_nov.xlsx")

# --- What did Iganga stop buying? ---
iganga = df[df["Customer"] == "Iganga Traders"]
print("MY COLUMNS ARE:")
print(df.columns.tolist())

iganga_by_product = iganga.pivot_table(
    index="Product",
    columns="Month",
    values="Revenue_UGX",
    aggfunc="sum",
    fill_value=0
)

print("\nIganga Traders - Revenue by Product:")
print(iganga_by_product)

# Same check for Top 3 droppers at once
top3 = ["Iganga Traders", "Nansana Traders", "Ntinda Mart"]
for cust in top3:
    print(f"\n--- {cust} ---")
    temp = df[df["Customer"] == cust].pivot_table(
        index="Product",
        columns="Month",
        values="Revenue_UGX",
        aggfunc="sum",
        fill_value=0
    )
    print(temp)