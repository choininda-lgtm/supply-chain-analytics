DROP VIEW IF EXISTS vw_seller_performance;

CREATE VIEW vw_seller_performance AS

WITH seller_order AS (
    SELECT
        oi.seller_id,
        oi.seller_city,
        oi.seller_state,
        oi.order_id,

        COUNT(*) AS total_items,
        SUM(oi.price) AS sales_value,
        SUM(oi.freight_value) AS freight_value,

        MAX(fo.order_status) AS order_status,

        MAX(
            CASE
                WHEN fo.order_status = 'delivered'
                 AND fo.order_purchase_timestamp IS NOT NULL
                 AND fo.order_delivered_carrier_date IS NOT NULL
                 AND fo.order_delivered_customer_date IS NOT NULL
                 AND fo.order_estimated_delivery_date IS NOT NULL
                 AND julianday(fo.order_delivered_carrier_date)
                     >= julianday(fo.order_purchase_timestamp)
                 AND julianday(fo.order_delivered_customer_date)
                     >= julianday(fo.order_delivered_carrier_date)
                THEN 1 ELSE 0
            END
        ) AS valid_delivery,

        MAX(fo.delivery_days) AS delivery_days,

        MAX(
            CASE
                WHEN fo.order_delivered_customer_date IS NOT NULL
                 AND fo.order_estimated_delivery_date IS NOT NULL
                 AND julianday(fo.order_delivered_customer_date)
                     > julianday(fo.order_estimated_delivery_date)
                THEN 1 ELSE 0
            END
        ) AS is_late

    FROM vw_order_item_detail oi

    LEFT JOIN vw_order_fulfillment fo
        ON oi.order_id = fo.order_id

    GROUP BY
        oi.seller_id,
        oi.seller_city,
        oi.seller_state,
        oi.order_id
)

SELECT
    seller_id,
    seller_city,
    seller_state,

    COUNT(*) AS total_orders,
    SUM(total_items) AS total_items,

    ROUND(SUM(sales_value), 2) AS total_sales_value,
    ROUND(SUM(freight_value), 2) AS total_freight_value,

    SUM(valid_delivery) AS eligible_orders,

    SUM(
        CASE
            WHEN valid_delivery = 1 AND is_late = 1
            THEN 1 ELSE 0
        END
    ) AS late_orders,

    SUM(
        CASE
            WHEN valid_delivery = 1 AND is_late = 0
            THEN 1 ELSE 0
        END
    ) AS on_time_orders,

    ROUND(
        AVG(
            CASE WHEN valid_delivery = 1
            THEN delivery_days END
        ), 2
    ) AS avg_delivery_days,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN valid_delivery = 1 AND is_late = 1
                THEN 1 ELSE 0
            END
        ) / NULLIF(SUM(valid_delivery), 0), 2
    ) AS late_delivery_rate

FROM seller_order

GROUP BY
    seller_id,
    seller_city,
    seller_state;
