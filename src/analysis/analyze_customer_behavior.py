from pathlib import Path
import pandas as pd

DATA = Path("data/raw")

customers = pd.read_csv(DATA / "olist_customers_dataset.csv")
orders = pd.read_csv(DATA / "olist_orders_dataset.csv")

df = orders.merge(
    customers[["customer_id", "customer_unique_id"]],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

orders_per_customer = (
    df.groupby("customer_unique_id")["order_id"]
    .nunique()
)

print("=" * 65)
print("CUSTOMER BEHAVIOR ANALYSIS")
print("=" * 65)

print("\n[1] CUSTOMER COUNTS")
print("Customer records:", f"{customers['customer_id'].nunique():,}")
print("Unique customers:", f"{customers['customer_unique_id'].nunique():,}")
print("Total orders:", f"{orders['order_id'].nunique():,}")

print("\n[2] ORDER FREQUENCY")
print("Customers with 1 order:", f"{(orders_per_customer == 1).sum():,}")
print("Customers with more than 1 order:", f"{(orders_per_customer > 1).sum():,}")
print("Maximum orders by one customer:", orders_per_customer.max())

print("\n[3] CUSTOMER ORDER DISTRIBUTION")
print(orders_per_customer.value_counts().sort_index().head(10).to_string())

print("\n[4] MERGE VALIDATION")
print("Orders before merge:", f"{len(orders):,}")
print("Rows after merge:", f"{len(df):,}")
print("Missing customer_unique_id:", f"{df['customer_unique_id'].isna().sum():,}")

print("\n[5] ANALYSIS COMPLETED")
