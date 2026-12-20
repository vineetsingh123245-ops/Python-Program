# Name: Vineet Singh | Roll No: 11605 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

nan = np.nan
data = [
    (1001, "2026-01-03", "North", "Electronics", "Laptop", 2, 55000),
    (1002, "2026-01-04", "South", "Electronics", "Phone", 5, 20000),
    (1003, "2026-01-05", "East", "Furniture", "Chair", 10, 3500),
    (1004, "2026-01-06", "West", "Furniture", "Desk", nan, 8000),
    (1005, "2026-01-07", "North", "Stationery", "Notebook", 100, 60),
    (1006, "2026-01-08", None, "Electronics", "Tablet", 3, 30000),
    (1007, "2026-01-09", "South", "Stationery", "Pen", 200, 15),
    (1008, "2026-01-10", "East", None, "Lamp", 6, 1200),
    (1009, "2026-01-11", "West", "Electronics", "Monitor", 4, nan),
    (1010, "2026-01-12", "North", "Furniture", "Sofa", 1, 25000),
    (1011, "2026-01-13", "South", "Electronics", "Phone", 7, 20000),
    (1012, "2026-01-14", "East", "Stationery", "Marker", 150, 25),
    (1013, "2026-01-15", "West", "Furniture", "Chair", 8, 3500),
    (1014, "2026-01-16", "North", "Electronics", "Laptop", 3, 55000),
    (1002, "2026-01-04", "South", "Electronics", "Phone", 5, 20000),   # duplicate
    (1005, "2026-01-07", "North", "Stationery", "Notebook", 100, 60),  # duplicate
]
cols = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=cols)
df["Date"] = pd.to_datetime(df["Date"])

print("Raw data:", df.shape, "| missing values:\n", df.isna().sum(), sep="\n")

# ---- Cleaning ----
df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("\nAfter cleaning:", df.shape, "| missing:", int(df.isna().sum().sum()))

# ---- Series arithmetic ----
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# ---- Data alignment demo (indexes align automatically; fill_value for gaps) ----
region_sales = df.groupby("Region")["Total_Sales"].sum()
region_target = pd.Series({"North": 200000, "South": 300000, "East": 50000})  # 'West' missing
print("\nSales - Target (aligned on Region index):")
print(region_sales.sub(region_target, fill_value=0))

# ---- loc / iloc filtering ----
print("\nHigh-value orders (loc):")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst 3 rows, first 4 columns (iloc):")
print(df.iloc[:3, :4])
print("\nNorth region, Units/Price (loc):")
print(df.loc[df["Region"] == "North", ["Product", "Units_Sold", "Unit_Price"]])

# ---- Grouped summaries ----
agg = {"Total_Sales": ["sum", "mean", "count"]}
print("\nBy Region:\n", df.groupby("Region").agg(agg))
print("\nBy Category:\n", df.groupby("Category").agg(agg))
print("\nDescribe:\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

df.to_csv("cleaned_sales.csv", index=False)
