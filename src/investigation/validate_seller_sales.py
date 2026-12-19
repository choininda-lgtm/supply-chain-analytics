import sqlite3

db = "db/supply_chain.db"

with sqlite3.connect(db) as conn:
    columns = conn.execute("""
        PRAGMA table_info(vw_order_item_detail)
    """).fetchall()

    print("ORDER ITEM DETAIL COLUMNS")
    print("=" * 70)

    for c in columns:
        print(c[1])

    print("\nSAMPLE SELLER SALES RECONCILIATION")
    print("=" * 70)

    result = conn.execute("""
        SELECT
            seller_id,
            COUNT(*) AS total_items,
            ROUND(SUM(price), 2) AS product_sales,
            ROUND(SUM(freight_value), 2) AS freight_value,
            ROUND(SUM(price + freight_value), 2) AS gross_item_value
        FROM vw_order_item_detail
        GROUP BY seller_id
        ORDER BY product_sales DESC
        LIMIT 5
    """).fetchall()

    for r in result:
        print(r)
