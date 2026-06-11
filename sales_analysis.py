"""
Retail Sales Data Analysis — Beginner Self-Study Project (2025)
A first hands-on data analysis project: loading data, cleaning it,
exploring trends, and visualising insights with Python & pandas.
This project built the foundations later used in the 2026 Data Quality
& Governance Framework.
"""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

np.random.seed(7)

# ---- Create a simple retail sales dataset ----
months = pd.date_range('2024-01-01', '2024-12-31', freq='MS')
categories = ['Electronics','Clothing','Home','Toys','Sports']
regions = ['North','South','East','West']

rows = []
for m in months:
    for cat in categories:
        for reg in regions:
            base = {'Electronics':5000,'Clothing':3000,'Home':2500,'Toys':1500,'Sports':2000}[cat]
            seasonal = 1.3 if m.month in [11,12] else (0.8 if m.month in [1,2] else 1.0)
            sales = round(base * seasonal * np.random.uniform(0.7,1.3), 2)
            units = int(sales / np.random.uniform(20,60))
            rows.append([m.strftime('%Y-%m'), cat, reg, sales, units])

df = pd.DataFrame(rows, columns=['month','category','region','sales_eur','units_sold'])

# Inject a few missing values to practise cleaning
df.loc[df.sample(frac=0.03, random_state=1).index, 'units_sold'] = np.nan

df.to_csv('sales_data.csv', index=False)

# ---- Basic cleaning ----
print("Missing values before cleaning:")
print(df.isna().sum())
df['units_sold'] = df['units_sold'].fillna(df['units_sold'].median())
print("\nMissing values after cleaning: 0")

# ---- Analysis ----
print("\n" + "="*50)
print("KEY INSIGHTS")
print("="*50)

total_sales = df['sales_eur'].sum()
print(f"Total annual sales: EUR {total_sales:,.0f}")

by_cat = df.groupby('category')['sales_eur'].sum().sort_values(ascending=False)
print(f"\nTop category: {by_cat.index[0]} (EUR {by_cat.iloc[0]:,.0f})")

by_region = df.groupby('region')['sales_eur'].sum().sort_values(ascending=False)
print(f"Top region: {by_region.index[0]} (EUR {by_region.iloc[0]:,.0f})")

by_month = df.groupby('month')['sales_eur'].sum()
print(f"Best month: {by_month.idxmax()} (EUR {by_month.max():,.0f})")

# ---- Visualisations ----
fig, axes = plt.subplots(2, 2, figsize=(12,8))
fig.suptitle("Retail Sales Analysis 2024", fontsize=15, fontweight='bold', color="#1F8A8A")

by_month.plot(kind='line', marker='o', ax=axes[0,0], color="#1F8A8A")
axes[0,0].set_title("Monthly Sales Trend", fontweight='bold')
axes[0,0].set_ylabel("Sales (EUR)")
axes[0,0].tick_params(axis='x', rotation=45, labelsize=7)

by_cat.plot(kind='bar', ax=axes[0,1], color="#16314D")
axes[0,1].set_title("Sales by Category", fontweight='bold')
axes[0,1].tick_params(axis='x', rotation=30, labelsize=8)

by_region.plot(kind='bar', ax=axes[1,0], color="#FF6600")
axes[1,0].set_title("Sales by Region", fontweight='bold')

pivot = df.pivot_table(values='sales_eur', index='category', columns='region', aggfunc='sum')
im = axes[1,1].imshow(pivot.values, cmap='YlGnBu', aspect='auto')
axes[1,1].set_xticks(range(len(pivot.columns))); axes[1,1].set_xticklabels(pivot.columns, fontsize=8)
axes[1,1].set_yticks(range(len(pivot.index))); axes[1,1].set_yticklabels(pivot.index, fontsize=8)
axes[1,1].set_title("Category x Region Heatmap", fontweight='bold')
fig.colorbar(im, ax=axes[1,1], shrink=0.7)

plt.tight_layout(rect=[0,0,1,0.96])
plt.savefig('sales_dashboard.png', dpi=120, bbox_inches='tight')
print("\nDashboard saved.")
