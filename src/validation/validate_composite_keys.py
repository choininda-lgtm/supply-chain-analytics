from pathlib import Path
import pandas as pd

DATA = Path("data/raw")

def load(name):
    return pd.read_csv(DATA / name)

items = load("olist_order_items_dataset.csv")
payments = load("olist_order_payments_dataset.csv")
reviews = load("olist_order_reviews_dataset.csv")

print("=" * 70)
print("COMPOSITE KEY & DATA GRAIN VALIDATION")
print("=" * 70)

def check_composite(df, columns, label):
    duplicated = df.duplicated(subset=columns).sum()
    print(f"{label}: {duplicated:,} duplicate combinations")

print("\n[1] ORDER ITEMS")
check_composite(
    items,
    ["order_id", "order_item_id"],
    "order_id + order_item_id"
)

print("\n[2] PAYMENTS")
check_composite(
    payments,
    ["order_id", "payment_sequential"],
    "order_id + payment_sequential"
)

print("\n[3] REVIEWS")
check_composite(
    reviews,
    ["review_id", "order_id"],
    "review_id + order_id"
)

print(
    "Review IDs associated with multiple orders:",
    f"{(reviews.groupby('review_id')['order_id'].nunique() > 1).sum():,}"
)

print(
    "Orders with multiple review IDs:",
    f"{(reviews.groupby('order_id')['review_id'].nunique() > 1).sum():,}"
)

print(
    "Maximum review records per order:",
    reviews.groupby("order_id").size().max()
)

print("\n[4] VALIDATION COMPLETED")
