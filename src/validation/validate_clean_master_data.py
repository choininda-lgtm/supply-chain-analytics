from pathlib import Path
import pandas as pd

DATA = Path("data/processed")

def load(filename):
    return pd.read_csv(DATA / filename)

customers = load("customers_clean.csv")
orders = load("orders_clean.csv")
products = load("products_clean.csv")
sellers = load("sellers_clean.csv")
geo = load("geolocation_clean.csv")

print("=" * 70)
print("CLEAN MASTER DATA VALIDATION")
print("=" * 70)

# 1. Row count and primary keys
print("\n[1] ROW COUNT & PRIMARY KEY")

tables = {
    "Customers": (customers, "customer_id"),
    "Orders": (orders, "order_id"),
    "Products": (products, "product_id"),
    "Sellers": (sellers, "seller_id"),
}

for name, (df, key) in tables.items():
    print(
        f"{name}: rows={len(df):,}, "
        f"duplicate_{key}={df[key].duplicated().sum():,}, "
        f"missing_{key}={df[key].isna().sum():,}"
    )

# 2. Foreign key validation
print("\n[2] FOREIGN KEY VALIDATION")

def check_fk(child, child_col, parent, parent_col, label):
    unmatched = (
        set(child[child_col].dropna())
        - set(parent[parent_col].dropna())
    )
    print(f"{label}: {len(unmatched):,} unmatched")

check_fk(
    orders, "customer_id",
    customers, "customer_id",
    "Orders -> Customers"
)

# 3. Missing values
print("\n[3] MISSING VALUES")

for name, df in {
    "Customers": customers,
    "Orders": orders,
    "Products": products,
    "Sellers": sellers,
    "Geolocation": geo,
}.items():
    print(f"{name}: {df.isna().sum().sum():,}")

# 4. Geolocation outliers
print("\n[4] GEOLOCATION OUTLIERS")

outside = geo[geo["outside_brazil_approx"] == True]

print("Outside approximate Brazil bounds:", f"{len(outside):,}")

if not outside.empty:
    print(
        outside[
            [
                "geolocation_zip_code_prefix",
                "geolocation_lat",
                "geolocation_lng",
                "geolocation_city",
                "geolocation_state",
            ]
        ].to_string(index=False)
    )

# 5. Coordinate ranges
print("\n[5] COORDINATE QUALITY")

print("Invalid coordinate pairs:", f"{(~geo['coordinate_valid']).sum():,}")
print("Latitude min:", geo["geolocation_lat"].min())
print("Latitude max:", geo["geolocation_lat"].max())
print("Longitude min:", geo["geolocation_lng"].min())
print("Longitude max:", geo["geolocation_lng"].max())

print("\n[6] VALIDATION COMPLETED")
