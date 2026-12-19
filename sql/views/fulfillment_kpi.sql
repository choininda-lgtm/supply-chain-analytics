DROP VIEW IF EXISTS vw_fulfillment_kpi;

CREATE VIEW vw_fulfillment_kpi AS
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
)

SELECT
    COUNT(*) AS total_orders,

    SUM(CASE
        WHEN order_status = 'delivered'
        THEN 1 ELSE 0
    END) AS delivered_orders,

    SUM(valid_delivery) AS eligible_orders,

    SUM(CASE
        WHEN valid_delivery = 1
         AND julianday(order_delivered_customer_date)
             > julianday(order_estimated_delivery_date)
        THEN 1 ELSE 0
    END) AS late_orders,

    SUM(CASE
        WHEN valid_delivery = 1
         AND julianday(order_delivered_customer_date)
             <= julianday(order_estimated_delivery_date)
        THEN 1 ELSE 0
    END) AS on_time_orders,

    ROUND(AVG(
        CASE
            WHEN valid_delivery = 1
            THEN julianday(order_delivered_customer_date)
                 - julianday(order_purchase_timestamp)
        END
    ), 2) AS average_delivery_days

FROM eligible;
