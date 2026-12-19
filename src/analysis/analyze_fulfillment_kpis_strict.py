import sqlite3
import pandas as pd

DB = "db/supply_chain.db"

query = """
WITH eligible AS (
    SELECT
        order_id,
        order_status,
        order_purchase_timestamp,
        order_delivered_carrier_date,
        order_delivered_customer_date,
        order_estimated_delivery_date,

        CASE
            WHEN order_status = 'delivered'
             AND order_purchase_timestamp IS NOT NULL
             AND order_delivered_carrier_date IS NOT NULL
             AND order_delivered_customer_date IS NOT NULL
             AND order_estimated_delivery_date IS NOT NULL
             AND julianday(order_delivered_carrier_date)
                 >= julianday(order_purchase_timestamp)
             AND julianday(order_delivered_customer_date)
                 >= julianday(order_delivered_carrier_date)
            THEN 1 ELSE 0
        END AS valid_delivery

    FROM stg_orders
),

metrics AS (
    SELECT
        COUNT(*) AS total_orders,

        SUM(
            CASE WHEN order_status = 'delivered'
            THEN 1 ELSE 0 END
        ) AS delivered_orders,

        SUM(valid_delivery) AS eligible_orders,

        SUM(
            CASE WHEN valid_delivery = 1
              AND julianday(order_delivered_customer_date)
                  > julianday(order_estimated_delivery_date)
            THEN 1 ELSE 0 END
        ) AS late_orders,

        SUM(
            CASE WHEN valid_delivery = 1
              AND julianday(order_delivered_customer_date)
                  <= julianday(order_estimated_delivery_date)
            THEN 1 ELSE 0 END
        ) AS on_time_orders,

        ROUND(
            AVG(
                CASE WHEN valid_delivery = 1
                THEN julianday(order_delivered_customer_date)
                   - julianday(order_purchase_timestamp)
                END
            ), 2
        ) AS average_delivery_days

    FROM eligible
)

SELECT
    *,
    ROUND(100.0 * late_orders / eligible_orders, 2)
        AS late_delivery_rate,
    ROUND(100.0 * on_time_orders / eligible_orders, 2)
        AS on_time_delivery_rate
FROM metrics;
"""

with sqlite3.connect(DB) as conn:
    result = pd.read_sql_query(query, conn)

    print("=" * 70)
    print("STRICT FULFILLMENT KPI - VALID CHRONOLOGY")
    print("=" * 70)
    print(result.to_string(index=False))

print("\nSTRICT KPI ANALYSIS COMPLETED")
