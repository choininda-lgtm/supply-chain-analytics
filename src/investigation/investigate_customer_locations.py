from pathlib import Path
import pandas as pd

DATA = Path("data/raw")

customers = pd.read_csv(DATA / "olist_customers_dataset.csv")
orders = pd.read_csv(DATA / "olist_orders_dataset.csv")

df = customers.merge(
    orders[["order_id", "customer_id", "order_purchase_timestamp"]],
    on="customer_id",
    how="left",
    validate="one_to_one"
)

print("=" * 70)
print("CUSTOMER LOCATION INVESTIGATION")
print("=" * 70)

print("\n[1] CUSTOMER ID TO ORDER MAPPING")
orders_per_id = df.groupby("customer_id")["order_id"].nunique()
print("Customer IDs with no order:", (orders_per_id == 0).sum())
print("Customer IDs with multiple orders:", (orders_per_id > 1).sum())

print("\n[2] CUSTOMERS WITH MULTIPLE STATES")
state_counts = (
    df.groupby("customer_unique_id")["customer_state"]
    .nunique()
)
multiple_states = state_counts[state_counts > 1].index

examples = (
    df[df["customer_unique_id"].isin(multiple_states)]
    .sort_values(["customer_unique_id", "order_purchase_timestamp"])
)

columns = [
    "customer_unique_id",
    "customer_id",
    "order_id",
    "order_purchase_timestamp",
    "customer_city",
    "customer_state",
    "customer_zip_code_prefix"
]

print(examples[columns].head(20).to_string(index=False))

print("\n[3] LOCATION VARIATION SUMMARY")
for col in ["customer_zip_code_prefix", "customer_city", "customer_state"]:
    counts = df.groupby("customer_unique_id")[col].nunique()
    print(f"{col}: {(counts > 1).sum():,} customers with multiple values")

print("\n[4] INVESTIGATION COMPLETED")
