# ===========================================
# Task 5: Data Analysis on CSV Files
# Objective: Analyze sales data using Pandas
# Tools: Python, Pandas, Matplotlib
# ===========================================

import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------
# 1️⃣ Load CSV File
# ------------------------------
# Replace 'sales_data.csv' with your dataset filename
df = pd.read_csv('sales_data.csv')

# ------------------------------
# 2️⃣ Explore the Dataset
# ------------------------------
print("\n🔹 First 5 Rows of Data:")
print(df.head())

print("\n🔹 Basic Info:")
print(df.info())

print("\n🔹 Summary Statistics:")
print(df.describe())

print("\n🔹 Missing Values:")
print(df.isnull().sum())

# ------------------------------
# 3️⃣ Analysis Examples
# ------------------------------

# (A) Total Sales by Product
if 'Product' in df.columns and 'Sales' in df.columns:
    sales_by_product = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
    print("\n🔹 Total Sales by Product:")
    print(sales_by_product)

    plt.figure(figsize=(8, 5))
    sales_by_product.plot(kind='bar', color='skyblue')
    plt.title('Total Sales by Product')
    plt.xlabel('Product')
    plt.ylabel('Total Sales')
    plt.tight_layout()
    plt.show()
else:
    print("\n⚠️ Columns 'Product' and 'Sales' not found in dataset.")

# (B) Total Sales by Region
if 'Region' in df.columns and 'Sales' in df.columns:
    sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
    print("\n🔹 Total Sales by Region:")
    print(sales_by_region)

    plt.figure(figsize=(8, 5))
    sales_by_region.plot(kind='barh', color='orange')
    plt.title('Total Sales by Region')
    plt.xlabel('Total Sales')
    plt.ylabel('Region')
    plt.tight_layout()
    plt.show()
else:
    print("\n⚠️ Columns 'Region' and 'Sales' not found in dataset.")

# (C) Monthly Sales Trend
if 'Date' in df.columns and 'Sales' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    monthly_sales = df.groupby(df['Date'].dt.to_period('M'))['Sales'].sum()
    print("\n🔹 Monthly Sales Trend:")
    print(monthly_sales)

    plt.figure(figsize=(10, 5))
    monthly_sales.plot(kind='line', marker='o', color='green')
    plt.title('Monthly Sales Trend')
    plt.xlabel('Month')
    plt.ylabel('Sales')
    plt.tight_layout()
    plt.show()
else:
    print("\n⚠️ Column 'Date' not found or invalid in dataset.")

# (D) Top 5 Performing Products
if 'Product' in df.columns and 'Sales' in df.columns:
    top5 = df.groupby('Product')['Sales'].sum().nlargest(5)
    plt.figure(figsize=(6, 6))
    top5.plot(kind='pie', autopct='%1.1f%%', startangle=140)
    plt.title('Top 5 Products by Sales')
    plt.ylabel('')
    plt.show()

# ------------------------------
# 4️⃣ Save Processed Data
# ------------------------------
df.to_csv('processed_sales_data.csv', index=False)
print("\n✅ Analysis Completed. Processed file saved as 'processed_sales_data.csv'.")