import pandas as pd

data = {
    "Product": ["Milk", "Bread", "Rice", "Milk", "Butter"],
    "Price": [30, 40, 60, 30, None]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Remove duplicate records
df = df.drop_duplicates()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing prices with 0
df["Price"] = df["Price"].fillna(0)

print("\nFinal Cleaned Data:")
print(df)
# Save cleaned data into CSV file
df.to_csv("cleaned_zepto_data.csv", index=False)

print("\nCleaned data saved successfully!")