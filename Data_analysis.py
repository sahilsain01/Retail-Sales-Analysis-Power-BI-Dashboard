import pandas as pd
import numpy as np
import os

desktop = r"C:\Users\sahil\OneDrive\Desktop"

# ✅ Load dataset
df = pd.read_csv(os.path.join(desktop, "sales_data.csv"))
print("Original Shape:", df.shape)


# STEP 1 — DATA SCRUBBING

df.drop_duplicates(inplace=True)
df.dropna(inplace=True)
df['Date'] = pd.to_datetime(df['Date'])
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
df['Target'] = pd.to_numeric(df['Target'], errors='coerce')
df['Returns'] = pd.to_numeric(df['Returns'], errors='coerce')

# Negative values hatao
df = df[df['Sales'] > 0]
df = df[df['Target'] > 0]

print("Cleaned Shape:", df.shape)


# STEP 2 — REVENUE EXPOSURE GAP

df['Exposure_Gap_%'] = ((df['Target'] - df['Sales']) / df['Target'] * 100).round(2)
df['Net_Sales'] = (df['Sales'] - df['Returns']).round(2)
df['Month'] = df['Date'].dt.to_period('M').astype(str)
df['Year'] = df['Date'].dt.year

print("\n✅ Avg Exposure Gap:", df['Exposure_Gap_%'].mean().round(2), "%")


# STEP 3 — GEO-LEVEL SEGMENTATION

geo_analysis = df.groupby(['Region', 'State', 'Category']).agg(
    Total_Sales    = ('Sales', 'sum'),
    Total_Target   = ('Target', 'sum'),
    Total_Returns  = ('Returns', 'sum'),
    Total_Units    = ('Units_Sold', 'sum'),
    Avg_Gap        = ('Exposure_Gap_%', 'mean')
).reset_index()

geo_analysis['Revenue_Exposure_Gap_%'] = (
    (geo_analysis['Total_Target'] - geo_analysis['Total_Sales'])
    / geo_analysis['Total_Target'] * 100
).round(2)

# 12% se zyada gap wale areas
high_exposure = geo_analysis[geo_analysis['Revenue_Exposure_Gap_%'] >= 12]
print(f"\n🚨 High Exposure Areas (>=12%): {len(high_exposure)} segments found")
print(high_exposure[['Region','State','Category','Revenue_Exposure_Gap_%']].head(10))


# STEP 4 — SAVE FILES FOR POWER BI

cleaned_path = os.path.join(desktop, "cleaned_sales.csv")
geo_path     = os.path.join(desktop, "geo_analysis.csv")

df.to_csv(cleaned_path, index=False)
geo_analysis.to_csv(geo_path, index=False)

print("\n✅ cleaned_sales.csv saved!")
print("✅ geo_analysis.csv saved!")