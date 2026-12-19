from pathlib import Path
import pandas as pd

DATA = Path("data/raw")

orders = pd.read_csv(DATA / "olist_orders_dataset.csv")
geo = pd.read_csv(DATA / "olist_geolocation_dataset.csv")
reviews = pd.read_csv(DATA / "olist_order_reviews_dataset.csv")
products = pd.read_csv(DATA / "olist_products_dataset.csv")

print("=" * 75)
print("OLIST BUSINESS DATA QUALITY VALIDATION")
print("=" * 75)

# 1. Order status distribution
print("\n[1] ORDER STATUS DISTRIBUTION")
print("-" * 75)
print(orders["order_status"].value_counts(dropna=False).to_string())

# 2. Missing delivery dates by order status
print("\n[2] MISSING ORDER DATES BY STATUS")
print("-" * 75)

date_columns = [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date"
]

for col in date_columns:
    print(f"\nMissing {col}:")
    result = orders.groupby("order_status")[col].apply(
        lambda x: x.isna().sum()
    )
    print(result.to_string())

# 3. Geolocation duplicate analysis
print("\n[3] GEOLOCATION DUPLICATE ANALYSIS")
print("-" * 75)

print("Total rows:", f"{len(geo):,}")
print("Exact duplicate rows:", f"{geo.duplicated().sum():,}")
print("Unique ZIP codes:", f"{geo['geolocation_zip_code_prefix'].nunique():,}")

zip_counts = geo.groupby("geolocation_zip_code_prefix").size()

print("ZIP codes with multiple records:", f"{(zip_counts > 1).sum():,}")
print("Maximum records for one ZIP code:", zip_counts.max())

print("\nTop 10 ZIP codes by record count:")
print(zip_counts.sort_values(ascending=False).head(10).to_string())

# 4. Review ID and order ID uniqueness
print("\n[4] REVIEW KEY VALIDATION")
print("-" * 75)

print("Review rows:", f"{len(reviews):,}")
print("Unique review IDs:", f"{reviews['review_id'].nunique():,}")
print("Duplicate review IDs:", f"{reviews['review_id'].duplicated().sum():,}")
print("Unique order IDs:", f"{reviews['order_id'].nunique():,}")
print("Orders with multiple review records:",
      f"{(reviews.groupby('order_id').size() > 1).sum():,}")

# 5. Product missing value details
print("\n[5] PRODUCT MISSING VALUE ANALYSIS")
print("-" * 75)

missing_columns = [
    "product_category_name",
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

for col in missing_columns:
    print(f"{col}: {products[col].isna().sum():,}")

print("\nSample products with missing category:")
print(
    products.loc[
        products["product_category_name"].isna(),
        ["product_id", "product_category_name"]
    ].head(10).to_string(index=False)
)

# 6. Date chronology validation
print("\n[6] ORDER DATE CHRONOLOGY")
print("-" * 75)

date_fields = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_fields:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

checks = {
    "Approval before purchase":
        orders["order_approved_at"] < orders["order_purchase_timestamp"],

    "Carrier delivery before purchase":
        orders["order_delivered_carrier_date"] < orders["order_purchase_timestamp"],

    "Customer delivery before carrier":
        orders["order_delivered_customer_date"] < orders["order_delivered_carrier_date"],

    "Customer delivery before purchase":
        orders["order_delivered_customer_date"] < orders["order_purchase_timestamp"],
}

for label, condition in checks.items():
    print(f"{label}: {condition.sum():,}")

print("\nVALIDATION COMPLETED")
