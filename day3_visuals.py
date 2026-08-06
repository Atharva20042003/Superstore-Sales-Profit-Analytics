import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Matplotlib Style Configuration
sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.size': 10, 'figure.autolayout': True})

# ----------------------------------------------------
# 1. Load Data & Setup Directories
# ----------------------------------------------------
file_path = r"F:\Data Analytices\Project_1_Superstore_Sales_Analytics\Data\Superstore.csv"
df = pd.read_csv(file_path, encoding='latin1')

os.makedirs("output", exist_ok=True)
os.makedirs("screenshots", exist_ok=True)

# Convert Order Date to datetime format
df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d-%m-%Y', errors='coerce')
df['YearMonth'] = df['Order Date'].dt.to_period('M')

print("=" * 60)
print("🚀 DAY 3: VISUAL ANALYTICS & INSIGHTS GENERATION")
print("=" * 60 + "\n")

# ----------------------------------------------------
# Task 1: Monthly Sales & Profit Trend
# ----------------------------------------------------
monthly_df = df.groupby('YearMonth').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum')
).reset_index()

monthly_df['YearMonth_Str'] = monthly_df['YearMonth'].astype(str)
monthly_df.to_csv("output/monthly_sales.csv", index=False)

# Line Chart: Sales Trend
plt.figure(figsize=(12, 5))
plt.plot(monthly_df['YearMonth_Str'], monthly_df['Total_Sales'], marker='o', color="#4d6679", linewidth=2)
plt.title("Monthly Sales Trend", fontsize=14, fontweight='bold')
plt.xlabel("Month-Year")
plt.ylabel("Sales ($)")
plt.xticks(rotation=60)
plt.tight_layout()
plt.savefig("screenshots/monthly_sales.png")
plt.close()

# Line Chart: Profit Trend
plt.figure(figsize=(12, 5))
plt.plot(monthly_df['YearMonth_Str'], monthly_df['Total_Profit'], marker='s', color='#2ca02c', linewidth=2)
plt.title("Monthly Profit Trend", fontsize=14, fontweight='bold')
plt.xlabel("Month-Year")
plt.ylabel("Profit ($)")
plt.xticks(rotation=60)
plt.tight_layout()
plt.savefig("screenshots/monthly_profit.png")
plt.close()

# ----------------------------------------------------
# Task 2: Discount vs Profit Analysis
# ----------------------------------------------------
discount_df = df.groupby('Discount').agg(
    Avg_Profit=('Profit', 'mean'),
    Total_Profit=('Profit', 'sum'),
    Total_Sales=('Sales', 'sum')
).reset_index()
discount_df.to_csv("output/discount_analysis.csv", index=False)

# Scatter Plot
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='Discount', y='Profit', alpha=0.5, color='#d62728')
plt.axhline(0, color='black', linestyle='--', linewidth=1)
plt.title("Discount vs Profit Analysis", fontsize=14, fontweight='bold')
plt.xlabel("Discount Rate")
plt.ylabel("Profit ($)")
plt.tight_layout()
plt.savefig("screenshots/discount_vs_profit.png")
plt.close()

# ----------------------------------------------------
# Task 3: Ship Mode Analysis
# ----------------------------------------------------
ship_df = df.groupby('Ship Mode').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum'),
    Total_Orders=('Order ID', 'nunique')
).reset_index()
ship_df.to_csv("output/ship_mode_analysis.csv", index=False)

# Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(data=ship_df, x='Ship Mode', y='Total_Sales', palette='Blues_d')
plt.title("Total Sales by Ship Mode", fontsize=14, fontweight='bold')
plt.ylabel("Sales ($)")
plt.tight_layout()
plt.savefig("screenshots/ship_mode_analysis.png")
plt.close()

# ----------------------------------------------------
# Task 4: State-wise Analysis (Top 10)
# ----------------------------------------------------
state_df = df.groupby('State').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum')
).reset_index()
state_df.to_csv("output/state_analysis.csv", index=False)

top_states_sales = state_df.sort_values(by='Total_Sales', ascending=False).head(10)
top_states_profit = state_df.sort_values(by='Total_Profit', ascending=False).head(10)

# Horizontal Bar Chart: Sales
plt.figure(figsize=(9, 5))
sns.barplot(data=top_states_sales, y='State', x='Total_Sales', palette='viridis')
plt.title("Top 10 States by Sales", fontsize=14, fontweight='bold')
plt.xlabel("Total Sales ($)")
plt.tight_layout()
plt.savefig("screenshots/top_states_sales.png")
plt.close()

# Horizontal Bar Chart: Profit
plt.figure(figsize=(9, 5))
sns.barplot(data=top_states_profit, y='State', x='Total_Profit', palette='magma')
plt.title("Top 10 States by Profit", fontsize=14, fontweight='bold')
plt.xlabel("Total Profit ($)")
plt.tight_layout()
plt.savefig("screenshots/top_states_profit.png")
plt.close()

print("✅ ALL CHARTS GENERATED IN 'screenshots/'")
print("✅ ALL ANALYSIS CSVs GENERATED IN 'output/'") 
print("=" * 60)

plt.show()