import pandas as pd
import numpy as np

np.random.seed(42)

districts = ["Kampala","Wakiso","Mukono","Jinja","Mbarara","Gulu","Mbale","Masaka","Entebbe","Lira"]
products = {
    "Coca-Cola 300ml": 24000, "Pepsi 300ml": 23000, "Fanta Orange 300ml": 23000,
    "Sprite 300ml": 23000, "Mirinda 300ml": 22000, "Rwenzori Water 500ml": 12000,
    "Nile Special 500ml": 36000, "Bell Lager 500ml": 35000, "Novida 300ml": 21000, "Stoney 300ml": 24000
}
customers = ["Kampala Mini Mart","Nakasero Kiosk","Wandegeya Shop","Mukono Traders","Jinja Wholesale","Mbarara Depot","Gulu Corner Shop","Mbale Supermarket","Masaka Stores","Entebbe Kiosk","Lira Wholesalers","Kawempe Shop","Ntinda Mart","Nansana Traders","Bweyogerere Shop","Kira Depot","Seeta Stores","Njeru Kiosk","Iganga Traders","Soroti Mart"]
reps = ["Amina","Brian","Daniel","Grace","Ivan","Sarah"]
payments = ["Cash","Mobile Money","Credit"]

rows = []
for i in range(720):
    month = np.random.choice([9,10,11], p=[0.32,0.34,0.34])
    day = np.random.randint(1,29)
    date = pd.Timestamp(2026, month, day)
    prod = np.random.choice(list(products.keys()))
    qty = np.random.choice([5,10,15,20,25,30,40,50,60], p=[0.15,0.2,0.18,0.15,0.12,0.08,0.05,0.04,0.03])
    district = np.random.choice(districts)
    if np.random.rand() < 0.08:
        district = district.lower()
    if np.random.rand() < 0.05:
        district = {"Kampala":"KLA","Wakiso":"WAK","Mukono":"MKN"}.get(district, district)
    prod_out = prod.lower() if np.random.rand() < 0.07 else prod
    rows.append({
        "Order_Date": date.date(),
        "Order_No": f"ORD-{1000+i}",
        "Customer": np.random.choice(customers),
        "District": district,
        "Product": prod_out,
        "Qty_Crates": qty,
        "Unit_Price_UGX": products[prod],
        "Payment_Method": np.random.choice(payments, p=[0.45,0.35,0.20]),
        "Sales_Rep": np.random.choice(reps)
    })

df = pd.DataFrame(rows)
df.to_excel("beverage_distribution_sep_nov_2026.xlsx", index=False)
print(f"Created! {len(df)} rows, {len(df.columns)} columns")
print(df.head())