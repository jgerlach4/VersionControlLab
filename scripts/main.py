import pandas as pd

df = pd.read_csv("../data/sales_data.csv")
df["date"] = pd.to_datetime(df["date"])
# Accuracy Check
negative_prices = (df["price"] < 0).sum()
current_date = pd.Timestamp.now()
future_date_count = (df["date"] > current_date).sum()
print("=== Accuracy Checks ===")
print(f"Negative Prices: {negative_prices}")
print(f"Number of Future Dates: {future_date_count}")
# Consistency Check
unique_products = df["product"].unique()
unique_count = df["product"].nunique()
print('')
print("=== Consistency Checks ===")
print(f"Unique products: {unique_products}")
print(f"Count of unique products: {unique_count}")
# Completeness Check
missing_values = df.isnull().sum()
completeness = df.notnull().mean().mean() * 100
print('')
print("=== Completeness Check ===")
print(f"Missing Values: {missing_values}")
print(f"Overall completeness rate: {completeness:.1f}%")
# Assertions
assert (df["price"] >= 0).all()