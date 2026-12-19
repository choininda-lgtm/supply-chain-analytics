
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/raw")

required_files = [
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

print("=" * 65)
print("OLIST DATASET INSPECTION")
print("=" * 65)

for filename in required_files:
    path = DATA_DIR / filename

    if not path.exists():
        print(f"\n[MISSING] {filename}")
        continue

    try:
        df = pd.read_csv(path)

        print(f"\n[OK] {filename}")
        print(f"Rows    : {len(df):,}")
        print(f"Columns : {len(df.columns)}")
        print(f"Missing : {df.isna().sum().sum():,}")

    except Exception as error:
        print(f"\n[ERROR] {filename}: {error}")

print("\nInspection completed.")