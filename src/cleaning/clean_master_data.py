from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
PROCESSED = Path("data/processed")
PROCESSED.mkdir(parents=True, exist_ok=True)

FILES = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
}

DATE_COLUMNS = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]

def load_csv(filename):
    path = RAW / filename

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    return pd.read_csv(path)

def clean_exact_duplicates(df):
    before = len(df)
    result = df.drop_duplicates().copy()
    removed = before - len(result)

    return result, removed

def save_csv(df, filename):
    path = PROCESSED / filename
    df.to_csv(path, index=False)
    print(f"Saved: {path} ({len(df):,} rows)")

print("=" * 75)
print("OLIST MASTER DATA CLEANING PIPELINE")
print("=" * 75)

summary = {}

# --------------------------------------------------
# 1. CUSTOMERS
# --------------------------------------------------
print("\n[1] CLEANING CUSTOMERS")

customers = load_csv(FILES["customers"])
customers, removed = clean_exact_duplicates(customers)

assert customers["customer_id"].is_unique, \
    "Duplicate customer_id detected!"

summary["customers"] = {
    "rows": len(customers),
    "duplicates_removed": removed,
    "missing_values": int(customers.isna().sum().sum()),
}

save_csv(customers, "customers_clean.csv")

# --------------------------------------------------
# 2. ORDERS
# --------------------------------------------------
print("\n[2] CLEANING ORDERS")

orders = load_csv(FILES["orders"])
orders, removed = clean_exact_duplicates(orders)

assert orders["order_id"].is_unique, \
    "Duplicate order_id detected!"

date_summary = {}

for column in DATE_COLUMNS:
    original = orders[column].notna().sum()

    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )

    failed = original - orders[column].notna().sum()
    date_summary[column] = failed

    print(f"{column}: {failed:,} parsing failures")

summary["orders"] = {
    "rows": len(orders),
    "duplicates_removed": removed,
    "missing_values": int(orders.isna().sum().sum()),
}

save_csv(orders, "orders_clean.csv")

# --------------------------------------------------
# 3. PRODUCTS
# --------------------------------------------------
print("\n[3] CLEANING PRODUCTS")

products = load_csv(FILES["products"])
products, removed = clean_exact_duplicates(products)

assert products["product_id"].is_unique, \
    "Duplicate product_id detected!"

summary["products"] = {
    "rows": len(products),
    "duplicates_removed": removed,
    "missing_values": int(products.isna().sum().sum()),
}

save_csv(products, "products_clean.csv")

# --------------------------------------------------
# 4. SELLERS
# --------------------------------------------------
print("\n[4] CLEANING SELLERS")

sellers = load_csv(FILES["sellers"])
sellers, removed = clean_exact_duplicates(sellers)

assert sellers["seller_id"].is_unique, \
    "Duplicate seller_id detected!"

summary["sellers"] = {
    "rows": len(sellers),
    "duplicates_removed": removed,
    "missing_values": int(sellers.isna().sum().sum()),
}

save_csv(sellers, "sellers_clean.csv")

# --------------------------------------------------
# 5. GEOLOCATION
# --------------------------------------------------
print("\n[5] CLEANING GEOLOCATION")

geo = load_csv(FILES["geolocation"])
geo, removed = clean_exact_duplicates(geo)

geo["geolocation_lat"] = pd.to_numeric(
    geo["geolocation_lat"], errors="coerce"
)

geo["geolocation_lng"] = pd.to_numeric(
    geo["geolocation_lng"], errors="coerce"
)

# Check global coordinate validity
invalid_lat = (
    geo["geolocation_lat"].notna()
    & ~geo["geolocation_lat"].between(-90, 90)
)

invalid_lng = (
    geo["geolocation_lng"].notna()
    & ~geo["geolocation_lng"].between(-180, 180)
)

# Brazil approximate bounding box: flag only, do not delete
outside_brazil = (
    ~geo["geolocation_lat"].between(-35.5, 5.5)
    | ~geo["geolocation_lng"].between(-74.5, -32.0)
)

geo["coordinate_valid"] = ~(
    geo["geolocation_lat"].isna()
    | geo["geolocation_lng"].isna()
    | invalid_lat
    | invalid_lng
)

geo["outside_brazil_approx"] = outside_brazil

print("Invalid latitude:", f"{invalid_lat.sum():,}")
print("Invalid longitude:", f"{invalid_lng.sum():,}")
print("Outside approximate Brazil bounds:", f"{outside_brazil.sum():,}")
print("Invalid or missing coordinate pairs:", f"{(~geo['coordinate_valid']).sum():,}")

summary["geolocation"] = {
    "rows": len(geo),
    "duplicates_removed": removed,
    "missing_values": int(geo.isna().sum().sum()),
    "invalid_coordinates": int((~geo["coordinate_valid"]).sum()),
}

save_csv(geo, "geolocation_clean.csv")

# --------------------------------------------------
# 6. FINAL SUMMARY
# --------------------------------------------------
print("\n" + "=" * 75)
print("CLEANING SUMMARY")
print("=" * 75)

for table, result in summary.items():
    print(f"\n{table.upper()}")
    for metric, value in result.items():
        print(f"  {metric}: {value:,}")

print("\nORDER DATE PARSING")
for column, failed in date_summary.items():
    print(f"  {column}: {failed:,} parsing failures")

print("\nOUTPUT DIRECTORY:", PROCESSED.resolve())
print("MASTER DATA CLEANING COMPLETED")
