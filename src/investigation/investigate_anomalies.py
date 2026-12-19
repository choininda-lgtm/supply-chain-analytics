from pathlib import Path
import pandas as pd

DATA = Path("data/raw")

orders = pd.read_csv(DATA / "olist_orders_dataset.csv")
reviews = pd.read_csv(DATA / "olist_order_reviews_dataset.csv")
products = pd.read_csv(DATA / "olist_products_dataset.csv")

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

print("=" * 75)
print("OLIST ANOMALY INVESTIGATION")
print("=" * 75)

# 1. Delivered orders with missing delivery dates
print("\n[1] DELIVERED ORDERS WITH MISSING DELIVERY DATES")
print("-" * 75)

mask = (
    (orders["order_status"] == "delivered") &
    (orders["order_delivered_customer_date"].isna())
)

print(orders.loc[mask, [
    "order_id",
    "order_status",
    "order_purchase_timestamp",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]].to_string(index=False))

# 2. Carrier date before purchase
print("\n[2] CARRIER DATE BEFORE PURCHASE")
print("-" * 75)

mask = (
    orders["order_delivered_carrier_date"] <
    orders["order_purchase_timestamp"]
)

cols = [
    "order_id",
    "order_status",
    "order_purchase_timestamp",
    "order_delivered_carrier_date",
    "order_delivered_customer_date"
]

print(orders.loc[mask, cols].head(20).to_string(index=False))
print("Total:", mask.sum())

# 3. Customer delivery before carrier
print("\n[3] CUSTOMER DELIVERY BEFORE CARRIER")
print("-" * 75)

mask = (
    orders["order_delivered_customer_date"] <
    orders["order_delivered_carrier_date"]
)

print(orders.loc[mask, cols].head(20).to_string(index=False))
print("Total:", mask.sum())

# 4. Duplicate review IDs
print("\n[4] DUPLICATE REVIEW IDs")
print("-" * 75)

duplicate_reviews = reviews[
    reviews.duplicated("review_id", keep=False)
].sort_values("review_id")

print(duplicate_reviews.head(30).to_string(index=False))
print("Rows involved:", len(duplicate_reviews))

# 5. Multiple reviews per order
print("\n[5] ORDERS WITH MULTIPLE REVIEWS")
print("-" * 75)

multi_order_ids = (
    reviews.groupby("order_id")
    .size()
    .loc[lambda x: x > 1]
    .index
)

print(
    reviews[reviews["order_id"].isin(multi_order_ids)]
    .sort_values("order_id")
    .head(30)
    .to_string(index=False)
)

print("Orders with multiple reviews:", len(multi_order_ids))

# 6. Products with missing physical attributes
print("\n[6] PRODUCTS WITH MISSING PHYSICAL ATTRIBUTES")
print("-" * 75)

physical_columns = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

mask = products[physical_columns].isna().any(axis=1)

print(
    products.loc[mask, ["product_id"] + physical_columns]
    .to_string(index=False)
)

print("\nINVESTIGATION COMPLETED")
