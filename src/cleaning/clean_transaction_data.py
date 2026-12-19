from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
PROCESSED = Path("data/processed")
PROCESSED.mkdir(parents=True, exist_ok=True)

def load_csv(filename):
    path = RAW / filename
    if not path.exists():
        raise FileNotFoundError(path)
    return pd.read_csv(path)

def clean_exact_duplicates(df):
    before = len(df)
    result = df.drop_duplicates().copy()
    return result, before - len(result)

def save_csv(df, filename):
    path = PROCESSED / filename
    df.to_csv(path, index=False)
    print(f"Saved: {path} ({len(df):,} rows)")

summary = {}

print("=" * 70)
print("OLIST TRANSACTION DATA CLEANING")
print("=" * 70)

# --------------------------------------------------
# 1. ORDER ITEMS
# --------------------------------------------------
print("\n[1] CLEANING ORDER ITEMS")

items = load_csv("olist_order_items_dataset.csv")
items, removed = clean_exact_duplicates(items)

items["shipping_limit_date"] = pd.to_datetime(
    items["shipping_limit_date"],
    errors="coerce"
)

assert not items.duplicated(
    subset=["order_id", "order_item_id"]
).any(), "Duplicate order item composite key!"

summary["order_items"] = {
    "rows": len(items),
    "duplicates_removed": removed,
    "missing_values": int(items.isna().sum().sum()),
    "invalid_price": int((items["price"] < 0).sum()),
    "invalid_freight": int((items["freight_value"] < 0).sum()),
    "invalid_shipping_date": int(items["shipping_limit_date"].isna().sum()),
}

save_csv(items, "order_items_clean.csv")

# --------------------------------------------------
# 2. PAYMENTS
# --------------------------------------------------
print("\n[2] CLEANING PAYMENTS")

payments = load_csv("olist_order_payments_dataset.csv")
payments, removed = clean_exact_duplicates(payments)

assert not payments.duplicated(
    subset=["order_id", "payment_sequential"]
).any(), "Duplicate payment composite key!"

summary["payments"] = {
    "rows": len(payments),
    "duplicates_removed": removed,
    "missing_values": int(payments.isna().sum().sum()),
    "invalid_payment_value": int((payments["payment_value"] < 0).sum()),
    "invalid_installments": int((payments["payment_installments"] < 1).sum()),
}

save_csv(payments, "payments_clean.csv")

# --------------------------------------------------
# 3. REVIEWS
# --------------------------------------------------
print("\n[3] CLEANING REVIEWS")

reviews = load_csv("olist_order_reviews_dataset.csv")
reviews, removed = clean_exact_duplicates(reviews)

assert not reviews.duplicated(
    subset=["review_id", "order_id"]
).any(), "Duplicate review composite key!"

review_date_columns = [
    "review_creation_date",
    "review_answer_timestamp",
]

date_failures = {}

for column in review_date_columns:
    original = reviews[column].notna().sum()

    reviews[column] = pd.to_datetime(
        reviews[column],
        errors="coerce"
    )

    date_failures[column] = (
        original - reviews[column].notna().sum()
    )

summary["reviews"] = {
    "rows": len(reviews),
    "duplicates_removed": removed,
    "missing_values": int(reviews.isna().sum().sum()),
    "invalid_review_score": int(
        (~reviews["review_score"].between(1, 5)).sum()
    ),
}

save_csv(reviews, "reviews_clean.csv")

# --------------------------------------------------
# 4. SUMMARY
# --------------------------------------------------
print("\n" + "=" * 70)
print("TRANSACTION CLEANING SUMMARY")
print("=" * 70)

for table, metrics in summary.items():
    print(f"\n{table.upper()}")
    for metric, value in metrics.items():
        print(f"  {metric}: {value:,}")

print("\nREVIEW DATE PARSING")
for column, failures in date_failures.items():
    print(f"  {column}: {failures:,} parsing failures")

print("\nTRANSACTION CLEANING COMPLETED")
print("Output directory:", PROCESSED.resolve())
