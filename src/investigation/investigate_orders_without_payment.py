import sqlite3

db = "db/supply_chain.db"

with sqlite3.connect(db) as conn:
    rows = conn.execute("""
        SELECT
            o.order_id,
            o.order_status,
            o.order_purchase_timestamp,
            o.order_approved_at,
            o.order_delivered_customer_date,
            o.order_estimated_delivery_date
        FROM stg_orders o
        LEFT JOIN vw_payment_summary p
            ON o.order_id = p.order_id
        WHERE p.order_id IS NULL
    """).fetchall()

    print("ORDERS WITHOUT PAYMENT")
    print("=" * 70)

    for row in rows:
        print(row)
