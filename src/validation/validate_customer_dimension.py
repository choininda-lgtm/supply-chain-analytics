from pathlib import Path
import pandas as pd

DATA = Path("data/raw")
customers = pd.read_csv(DATA / "olist_customers_dataset.csv")

print("=" * 65)
print("CUSTOMER DIMENSION VALIDATION")
print("=" * 65)

print("\n[1] CUSTOMER ID MAPPING")
print("Rows:", f"{len(customers):,}")
print("Unique customer_id:", f"{customers['customer_id'].nunique():,}")
print("Unique customer_unique_id:", f"{customers['customer_unique_id'].nunique():,}")

ids_per_customer = customers.groupby("customer_unique_id")["customer_id"].nunique()

print(
    "Unique customers with multiple customer_id:",
    f"{(ids_per_customer > 1).sum():,}"
)
print("Maximum customer_id per unique customer:", ids_per_customer.max())

print("\n[2] LOCATION CONSISTENCY")

for column in [
    "customer_zip_code_prefix",
    "customer_city",
    "customer_state"
]:
    counts = customers.groupby("customer_unique_id")[column].nunique()
    inconsistent = (counts > 1).sum()

    print(f"{column}:")
    print(f"  Customers with multiple values: {inconsistent:,}")

print("\n[3] CUSTOMER STATE DISTRIBUTION")
print(
    customers.groupby("customer_state")["customer_unique_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
    .to_string()
)

print("\n[4] VALIDATION COMPLETED")
