import sqlite3
import pandas as pd

DB = "db/supply_chain.db"

with sqlite3.connect(DB) as conn:

    print("=" * 70)
    print("ORDER FULFILLMENT KPI ANALYSIS")
    print("=" * 70)

    # Overall fulfillment metrics
    query = """
    SELECT
        COUNT(*) AS total_orders,

        SUM(CASE
            WHEN order_status = 'delivered'
            THEN 1 ELSE 0
        END) AS delivered_orders,

        ROUND(AVG(
            CASE
                WHEN order_status = 'delivered'
                THEN delivery_days
            END
        ), 2) AS average_delivery_days,

        SUM(CASE
            WHEN is_late_delivery = 1
            THEN 1 ELSE 0
        END) AS late_orders,

        SUM(CASE
            WHEN is_late_delivery = 0
            THEN 1 ELSE 0
        END) AS on_time_orders,

        SUM(CASE
            WHEN is_late_delivery IS NOT NULL
            THEN 1 ELSE 0
        END) AS eligible_delivery_orders,

        SUM(missing_delivery_date_flag)
            AS missing_delivery_dates,

        SUM(carrier_before_purchase_flag)
            AS carrier_before_purchase,

        SUM(customer_before_carrier_flag)
            AS customer_before_carrier

    FROM vw_order_fulfillment
    """

    result = pd.read_sql_query(query, conn)
    print("\n[1] OVERALL KPI")
    print(result.to_string(index=False))

    # Order status distribution
    print("\n[2] ORDER STATUS DISTRIBUTION")

    status = pd.read_sql_query("""
        SELECT
            order_status,
            COUNT(*) AS total_orders
        FROM vw_order_fulfillment
        GROUP BY order_status
        ORDER BY total_orders DESC
    """, conn)

    print(status.to_string(index=False))

    # Late vs on-time rate
    print("\n[3] DELIVERY PERFORMANCE")

    performance = pd.read_sql_query("""
        SELECT
            COUNT(*) AS eligible_orders,

            SUM(is_late_delivery) AS late_orders,

            SUM(
                CASE
                    WHEN is_late_delivery = 0
                    THEN 1 ELSE 0
                END
            ) AS on_time_orders,

            ROUND(
                100.0 * SUM(is_late_delivery) / COUNT(*),
                2
            ) AS late_delivery_rate,

            ROUND(
                100.0 * SUM(
                    CASE
                        WHEN is_late_delivery = 0
                        THEN 1 ELSE 0
                    END
                ) / COUNT(*),
                2
            ) AS on_time_delivery_rate

        FROM vw_order_fulfillment
        WHERE is_late_delivery IS NOT NULL
    """, conn)

    print(performance.to_string(index=False))

print("\nKPI ANALYSIS COMPLETED")
