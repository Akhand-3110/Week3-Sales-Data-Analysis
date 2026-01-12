import pandas as pd
df = pd.read_csv("sales_data.csv")

print("📊 SALES DATA PREVIEW")
print(df.head())
print("\n📋 DATASET INFO")
print(df.info())

print("\n📐 DATASET SHAPE")
print(df.shape)
print("\n🧹 CLEANING DATA")

df['Quantity'].fillna(0, inplace=True)
df['Total_Sales'].fillna(df['Quantity'] * df['Price'], inplace=True)
df.drop_duplicates(inplace=True)
total_revenue = df['Total_Sales'].sum()
average_sale = df['Total_Sales'].mean()
max_sale = df['Total_Sales'].max()

best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()
print("\n📈 SALES ANALYSIS REPORT")
print(f"Total Revenue: ₹{total_revenue:.2f}")
print(f"Average Sale Value: ₹{average_sale:.2f}")
print(f"Highest Single Sale: ₹{max_sale:.2f}")
print(f"Best Selling Product: {best_product}")
