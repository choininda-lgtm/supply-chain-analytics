from pathlib import Path
import sqlite3

DB_PATH = Path("db/supply_chain.db")
SQL_PATH = Path("sql/views/analytical_views.sql")

sql = SQL_PATH.read_text(encoding="utf-8")

with sqlite3.connect(DB_PATH) as conn:
    conn.executescript(sql)

    views = [
        "vw_order_fulfillment",
        "vw_order_item_detail",
        "vw_payment_summary",
        "vw_review_summary",
    ]

    print("=" * 65)
    print("ANALYTICAL VIEWS VALIDATION")
    print("=" * 65)

    for view in views:
        count = conn.execute(
            f"SELECT COUNT(*) FROM {view}"
        ).fetchone()[0]

        print(f"{view:28} {count:>12,} rows")

    print("\n[FULFILLMENT SAMPLE]")
    rows = conn.execute("""
        SELECT
            order_status,
            delivery_days,
            is_late_delivery
        FROM vw_order_fulfillment
        WHERE order_status = 'delivered'
        LIMIT 5
    """).fetchall()

    for row in rows:
        print(row)

    print("\n[ITEM DETAIL SAMPLE]")
    rows = conn.execute("""
        SELECT
            product_category_english,
            price,
            freight_value,
            item_total_value
        FROM vw_order_item_detail
        LIMIT 5
    """).fetchall()

    for row in rows:
        print(row)

    print("\n[PAYMENT SUMMARY SAMPLE]")
    rows = conn.execute("""
        SELECT *
        FROM vw_payment_summary
        LIMIT 5
    """).fetchall()

    for row in rows:
        print(row)

    print("\n[REVIEW SUMMARY SAMPLE]")
    rows = conn.execute("""
        SELECT *
        FROM vw_review_summary
        LIMIT 5
    """).fetchall()

    for row in rows:
        print(row)

print("\nAnalytical views created successfully.")

