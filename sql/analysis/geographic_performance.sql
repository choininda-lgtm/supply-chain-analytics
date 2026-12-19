WITH geographic_orders AS (
    SELECT
        customer_state,
        order_id,
        order_status,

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
        END AS valid_delivery,

        julianday(order_delivered_customer_date)
            - julianday(order_purchase_timestamp) AS delivery_days,

        CASE
            WHEN julianday(order_delivered_customer_date)
                 > julianday(order_estimated_delivery_date)
            THEN 1 ELSE 0
        END AS is_late

    FROM vw_order_fulfillment
)

SELECT
    customer_state,
    COUNT(*) AS total_orders,

    SUM(
        CASE WHEN order_status = 'delivered'
        THEN 1 ELSE 0 END
    ) AS delivered_orders,

    SUM(valid_delivery) AS eligible_orders,

    SUM(
        CASE WHEN valid_delivery = 1 AND is_late = 1
        THEN 1 ELSE 0 END
    ) AS late_orders,

    SUM(
        CASE WHEN valid_delivery = 1 AND is_late = 0
        THEN 1 ELSE 0 END
    ) AS on_time_orders,

    ROUND(
        AVG(CASE WHEN valid_delivery = 1
            THEN delivery_days END), 2
    ) AS avg_delivery_days,

    ROUND(
        100.0 * SUM(
            CASE WHEN valid_delivery = 1 AND is_late = 1
            THEN 1 ELSE 0 END
        ) / NULLIF(SUM(valid_delivery), 0), 2
    ) AS late_delivery_rate,

    ROUND(
        100.0 * SUM(
            CASE WHEN valid_delivery = 1 AND is_late = 0
            THEN 1 ELSE 0 END
        ) / NULLIF(SUM(valid_delivery), 0), 2
    ) AS on_time_delivery_rate

FROM geographic_orders
GROUP BY customer_state
ORDER BY total_orders DESC;
