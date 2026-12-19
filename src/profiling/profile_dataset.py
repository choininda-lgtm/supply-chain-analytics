from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/raw")

files = [
    "olist_customers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv",
]

print("=" * 75)
print("OLIST DATA QUALITY PROFILING")
print("=" * 75)

for filename in files:
    path = DATA_DIR / filename
    df = pd.read_csv(path)

    print(f"\n{'=' * 75}")
    print(f"DATASET: {filename}")
    print(f"{'=' * 75}")

    print(f"Rows           : {len(df):,}")
    print(f"Columns        : {len(df.columns)}")
    print(f"Duplicate rows : {df.duplicated().sum():,}")

    report = pd.DataFrame({
        "Data Type": df.dtypes.astype(str),
        "Missing": df.isna().sum(),
        "Missing (%)": (df.isna().mean() * 100).round(2),
        "Unique Values": df.nunique(dropna=True)
    })

    print("\nCOLUMN PROFILING:")
    print(report.to_string())

print("\nDATA QUALITY PROFILING COMPLETED")
