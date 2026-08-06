import pandas as pd
# file_path = r"F:\Data Analytices\Project_1_Superstore_Sales_Analytics\Data\Superstore.csv"

# df = pd.read_csv(file_path, encoding='latin1')
# print("✅ Data successfully load !\n")

# print('First 5 rows of the dataset:')
# print(df.head())

# print('shape and columns of the dataset:')
# print(df.shape)
# print(df.columns.tolist())

# print("\n=== 3. Data Info ===")
# print(df.info())

# print("last 5 rows of the dataset:")
# print(df.tail())

# print("columns.tolist() of the dataset:")
# print(df.columns.tolist())

# print("describe the dataset:")
# print(df.describe())

#     def missing_values(self):
#         print("=== MISSING VALUES PER COLUMN ===")
#         missing_counts = self.data.isna().sum()
#         print(missing_counts)
#         return missing_counts

# duplicate_count = df.duplicated().sum()
# print(f"\nTotal Duplicates found: {duplicate_count}")

# if duplicate_count > 0:
#     df.drop_duplicates(inplace=True)
#     print("Duplicates removed successfully!")
# else:
#     print("No duplicates to remove.")



file_path = r"F:\Data Analytices\Project_1_Superstore_Sales_Analytics\Data\Superstore.csv"
df = pd.read_csv(file_path, encoding='latin1')

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_products = df["Product ID"].nunique()

print("\n=== BASIC BUSINESS SUMMARY ===")
print(f"Total Sales     : ${total_sales:,.2f}")
print(f"Total Profit    : ${total_profit:,.2f}")
print(f"Total Orders    : {total_orders:,}")
print(f"Total Customers : {total_customers:,}")
print(f"Total Products  : {total_products:,}")
