# import pandas as pd
# import os

# file_path = r"F:\Data Analytices\Project_1_Superstore_Sales_Analytics\Data\Superstore.csv"

# df = pd.read_csv(file_path, encoding='latin1')
# print("✅ Data successfully load !\n")


# os.makedirs("output", exist_ok=True)
# print("=" * 60)
# print("🚀 DAY 2: SUPERSTORE BUSINESS ANALYSIS RUNNING")
# print("=" * 60 + "\n")


# category_df = df.groupby("Category").agg(
#     Total_Sales=("Sales", "sum"),
#     Total_Profit=("Profit", "sum"),
#     Avg_Sales=("Sales", "mean"),
#     Avg_Profit=("Profit", "mean")
# ).reset_index()
# category_df.to_csv("output/category_analysis.csv", index=False)

# print("📌 TASK 1: CATEGORY ANALYSIS")
# print(category_df.to_string(index=False))
# top_cat_sales = category_df.sort_values(by="Total_Sales", ascending=False).iloc[0]["Category"]
# top_cat_profit = category_df.sort_values(by="Total_Profit", ascending=False).iloc[0]["Category"]
# print(f"💡 Insights: Highest Sales: {top_cat_sales} | Highest Profit: {top_cat_profit}\n")


# region_df=df.groupby("Region").agg(
#     Total_sales = ("Sales","sum"),
#     Total_profit = ("Profit", "sum"),
#     Total_orders = ("Order ID", "nunique")

# ).reset_index()
# region_df.to_csv("output/region_analysis.csv", index=False)

# print("📌 TASK 2: REGIONAL ANALYSIS")
# print(region_df.to_string(index=False))
# top_region_sales =region_df.sort_values(by="Total_sales", ascending=False).iloc[0]["Region"]
# top_region_profit = region_df.sort_values(by="Total_profit", ascending=False).iloc[0]["Region"]
# print(f"💡 Insights: Best Region: {top_region_sales} | Lowest Profit Region: {top_region_profit}\n")



# segment_df = df.groupby("Segment").agg(
#     Total_Sales=('Sales', 'sum'),
#     Total_Profit=('Profit', 'sum')
# ).reset_index()

# segment_df.to_csv("output/segment_analysis.csv", index=False)

# print("📌 TASK 3: SEGMENT ANALYSIS")
# print(segment_df.to_string(index=False))
# top_seg = segment_df.sort_values(by="Total_Sales", ascending=False).iloc[0]["Segment"]
# print(f"💡 Insights: Top Revenue Segment: {top_seg}\n")

# # Task 4: Customer Analysis (Top 10)
# # ----------------------------------------------------
# top_cust_sales = df.groupby(["Customer ID", "Customer Name"]).agg(
#     Total_Sales=('Sales', 'sum'),
#     Total_Profit=('Profit', 'sum')
# ).reset_index().sort_values(by="Total_Sales", ascending=False).head(10)

# top_cust_sales.to_csv("output/customer_analysis.csv", index=False)

# print("📌 TASK 4: TOP 10 CUSTOMERS BY SALES")
# print(top_cust_sales.to_string(index=False))
# print("\n")

# # ----------------------------------------------------
# # Task 5: Product Analysis
# # ----------------------------------------------------

# product_agg = df.groupby(["Product ID", "Product Name"]).agg(
#     Total_Sales=('Sales', 'sum'),
#     Total_Profit=('Profit', 'sum')
# ).reset_index()

# print("📌 TASK 5: PRODUCT ANALYSIS")
# top_products_sales = product_agg.sort_values(by="Total_Sales", ascending=False).head(10)
# top_products_profit = product_agg.sort_values(by="Total_Profit", ascending=False).head(10)
# loss_products = product_agg.sort_values(by="Total_Profit", ascending=True).head(10)

# product_summary = pd.concat([
#     top_products_sales.assign(Type="Top 10 Sales"),
#     top_products_profit.assign(Type="Top 10 Profit"),
#     loss_products.assign(Type="Bottom 10 Loss Making")
# ])
# product_summary.to_csv("output/product_analysis.csv", index=False)

# print("📌 TASK 5: BOTTOM 10 LOSS-MAKING PRODUCTS (Needs Review)")
# print(loss_products[["Product Name", "Total_Sales", "Total_Profit"]].head(5).to_string(index=False))
# -
# print("\n" + "=" * 60)
# print("✅ ALL 5 CSV FILES SAVED IN 'output/' FOLDER SUCCESSFULLY!")
# print("=" * 60 + "\n")


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.size': 10, 'figure.autolayout': True})

file_path =r"F:\Data Analytices\Project_1_Superstore_Sales_Analytics\Data\Superstore.csv"
df = pd.read_csv(file_path, encoding='latin1')

os.makedirs("output", exist_ok=True)
os.makedirs("screenshots", exist_ok=True)

# Convert Order Date to datetime format
df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d-%m-%Y', errors='coerce')
df['YearMonth'] = df['Order Date'].dt.to_period('M')

print("=" * 60)
print("🚀 DAY 3: VISUAL ANALYTICS & INSIGHTS GENERATION")
print("=" * 60 + "\n")