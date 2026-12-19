from pathlib import Path
import pandas as pd

DATA = Path("data/processed")

FILES = {
    "customers": "customers_clean.csv",
    "orders": "orders_clean.csv",
    "products": "products_clean.csv",
    "sellers": "sellers_clean.csv",
    "geolocation": "geolocation_clean.csv",
    "order_items": "order_items_clean.csv",
    "payments": "payments_qa.csv",
    "reviews": "reviews_qa.csv",
}

print("=" * 75)
print("FINAL DATA QUALITY VALIDATION")
print("=" * 75)

tables = {}

for name, filename in FILES.items():
    path = DATA / filename

    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    tables[name] = pd.read_csv(path)

# --------------------------------------------------
# 1. ROW COUNTS
# --------------------------------------------------
print("\n[1] ROW COUNTS")

for name, df in tables.items():
    print(f"{name:15} {len(df):>12,} rows")

# --------------------------------------------------
# 2. PRIMARY / COMPOSITE KEY CHECKS
# --------------------------------------------------
print("\n[2] KEY VALIDATION")

key_checks = {
    "customers.customer_id": ("customers", ["customer_id"]),
    "orders.order_id": ("orders", ["order_id"]),
    "products.product_id": ("products", ["product_id"]),
    "sellers.seller_id": ("sellers", ["seller_id"]),
    "order_items.order_id + order_item_id": (
        "order_items", ["order_id", "order_item_id"]
    ),
    "payments.order_id + payment_sequential": (
        "payments", ["order_id", "payment_sequential"]
    ),
    "reviews.review_id + order_id": (
        "reviews", ["review_id", "order_id"]
    ),
}

for label, (table_name, columns) in key_checks.items():
    df = tables[table_name]
    duplicates = df.duplicated(subset=columns).sum()
    missing = df[columns].isna().any(axis=1).sum()

    print(
        f"{label}: duplicates={duplicates:,}, "
        f"missing_key_rows={missing:,}"
    )

# --------------------------------------------------
# 3. FOREIGN KEY VALIDATION
# --------------------------------------------------
print("\n[3] FOREIGN KEY VALIDATION")

relationships = [
    ("orders", "customer_id", "customers", "customer_id"),
    ("order_items", "order_id", "orders", "order_id"),
    ("order_items", "product_id", "products", "product_id"),
    ("order_items", "seller_id", "sellers", "seller_id"),
    ("payments", "order_id", "orders", "order_id"),
    ("reviews", "order_id", "orders", "order_id"),
]

for child, child_col, parent, parent_col in relationships:
    unmatched = (
        ~tables[child][child_col].isin(tables[parent][parent_col])
    ).sum()

    print(
        f"{child}.{child_col} -> {parent}.{parent_col}: "
        f"{unmatched:,} unmatched"
    )

# --------------------------------------------------
# 4. NUMERIC BUSINESS RULES
# --------------------------------------------------
print("\n[4] NUMERIC VALIDATION")

items = tables["order_items"]
payments = tables["payments"]
reviews = tables["reviews"]

print("Negative item prices:", (items["price"] < 0).sum())
print("Negative freight values:", (items["freight_value"] < 0).sum())
print("Negative payment values:", (payments["payment_value"] < 0).sum())
print(
    "Invalid review scores:",
    (~reviews["review_score"].between(1, 5)).sum()
)
print(
    "Invalid installment flags:",
    payments["invalid_installment_count"].sum()
)

# --------------------------------------------------
# 5. DATE VALIDATION
# --------------------------------------------------
print("\n[5] DATE VALIDATION")

orders = tables["orders"]

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]

for column in date_columns:
    parsed = pd.to_datetime(orders[column], errors="coerce")
    invalid = orders[column].notna() & parsed.isna()

    print(f"{column}: invalid date values={invalid.sum():,}")

purchase = pd.to_datetime(
    orders["order_purchase_timestamp"], errors="coerce"
)
carrier = pd.to_datetime(
    orders["order_delivered_carrier_date"], errors="coerce"
)
delivered = pd.to_datetime(
    orders["order_delivered_customer_date"], errors="coerce"
)

print(
    "Carrier date before purchase:",
    (carrier < purchase).sum()
)
print(
    "Customer delivery before carrier:",
    (delivered < carrier).sum()
)
print(
    "Delivered orders missing customer delivery date:",
    (
        (orders["order_status"] == "delivered") &
        orders["order_delivered_customer_date"].isna()
    ).sum()
)

# --------------------------------------------------
# 6. QUALITY FLAG CHECKS
# --------------------------------------------------
print("\n[6] QUALITY FLAG CHECKS")

print(
    "Payment invalid installment flag:",
    payments["invalid_installment_count"].sum()
)
print(
    "Review rows without comments:",
    (~reviews["has_review_comment"]).sum()
)
print(
    "Review rows with comments:",
    reviews["has_review_comment"].sum()
)

print("\n[7] VALIDATION COMPLETED")
print("No rows were modified by this validation script.")
