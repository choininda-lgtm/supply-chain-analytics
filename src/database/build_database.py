from pathlib import Path
import sqlite3
import pandas as pd

BASE = Path(".")
DATA = BASE / "data" / "processed"
DB_DIR = BASE / "db"
DB_DIR.mkdir(exist_ok=True)

DB_PATH = DB_DIR / "supply_chain.db"

FILES = {
    "stg_customers": "customers_clean.csv",
    "stg_orders": "orders_clean.csv",
    "stg_products": "products_clean.csv",
    "stg_sellers": "sellers_clean.csv",
    "stg_geolocation": "geolocation_clean.csv",
    "stg_order_items": "order_items_clean.csv",
    "stg_payments": "payments_qa.csv",
    "stg_reviews": "reviews_qa.csv",
}

print("=" * 70)
print("BUILDING SUPPLY CHAIN SQLITE DATABASE")
print("=" * 70)

if DB_PATH.exists():
    DB_PATH.unlink()
    print("Existing database replaced.")

connection = sqlite3.connect(DB_PATH)

try:
    for table_name, filename in FILES.items():
        file_path = DATA / filename

        print(f"\nLoading {filename}...")

        df = pd.read_csv(file_path)

        # Store each cleaned dataset as a separate staging table.
        df.to_sql(
            table_name,
            connection,
            if_exists="replace",
            index=False
        )

        count = connection.execute(
            f"SELECT COUNT(*) FROM {table_name}"
        ).fetchone()[0]

        print(f"Table: {table_name}")
        print(f"Rows : {count:,}")

    # Indexes for commonly used join and filter columns.
    indexes = [
        "CREATE INDEX idx_orders_customer ON stg_orders(customer_id)",
        "CREATE INDEX idx_items_order ON stg_order_items(order_id)",
        "CREATE INDEX idx_items_product ON stg_order_items(product_id)",
        "CREATE INDEX idx_items_seller ON stg_order_items(seller_id)",
        "CREATE INDEX idx_payments_order ON stg_payments(order_id)",
        "CREATE INDEX idx_reviews_order ON stg_reviews(order_id)",
        "CREATE INDEX idx_customers_unique ON stg_customers(customer_unique_id)",
    ]

    for statement in indexes:
        connection.execute(statement)

    connection.commit()

    print("\n" + "=" * 70)
    print("DATABASE SUMMARY")
    print("=" * 70)

    tables = connection.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name LIKE 'stg_%'
        ORDER BY name
    """).fetchall()

    total_rows = 0

    for (table_name,) in tables:
        count = connection.execute(
            f"SELECT COUNT(*) FROM {table_name}"
        ).fetchone()[0]

        total_rows += count
        print(f"{table_name:20} {count:>12,}")

    print("-" * 40)
    print(f"{'TOTAL':20} {total_rows:>12,}")

    print("\nDatabase created successfully:")
    print(DB_PATH)

finally:
    connection.close()
