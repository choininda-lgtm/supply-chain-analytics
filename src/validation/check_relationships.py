from pathlib import Path
import pandas as pd

DATA = Path("data/raw")

def load(name):
    return pd.read_csv(DATA / name)

customers = load("olist_customers_dataset.csv")
orders = load("olist_orders_dataset.csv")
items = load("olist_order_items_dataset.csv")
payments = load("olist_order_payments_dataset.csv")
reviews = load("olist_order_reviews_dataset.csv")
products = load("olist_products_dataset.csv")
sellers = load("olist_sellers_dataset.csv")

print("=" * 70)
print("OLIST RELATIONSHIP VALIDATION")
print("=" * 70)

def check_fk(child, child_col, parent, parent_col, label):
    missing = set(child[child_col].dropna()) - set(parent[parent_col].dropna())
    print(f"{label}: {len(missing):,} unmatched records")

print("\n[1] FOREIGN KEY VALIDATION")

check_fk(orders, "customer_id", customers, "customer_id",
         "Orders -> Customers")

check_fk(items, "order_id", orders, "order_id",
         "Order Items -> Orders")

check_fk(items, "product_id", products, "product_id",
         "Order Items -> Products")

check_fk(items, "seller_id", sellers, "seller_id",
         "Order Items -> Sellers")

check_fk(payments, "order_id", orders, "order_id",
         "Payments -> Orders")

check_fk(reviews, "order_id", orders, "order_id",
         "Reviews -> Orders")

print("\n[2] PRIMARY KEY DUPLICATE CHECK")

keys = {
    "Customers": (customers, "customer_id"),
    "Orders": (orders, "order_id"),
    "Products": (products, "product_id"),
    "Sellers": (sellers, "seller_id"),
}

for name, (df, key) in keys.items():
    print(f"{name}: {df[key].duplicated().sum():,} duplicate keys")

print("\n[3] ORDER ITEM GRAIN")

print("Total order items:", f"{len(items):,}")
print("Unique orders in items:", f"{items['order_id'].nunique():,}")
print("Orders with multiple items:",
      f"{(items.groupby('order_id').size() > 1).sum():,}")

print("\n[4] PAYMENT GRAIN")

print("Total payment records:", f"{len(payments):,}")
print("Orders with multiple payment records:",
      f"{(payments.groupby('order_id').size() > 1).sum():,}")

print("\n[5] RELATIONSHIP VALIDATION COMPLETED")
