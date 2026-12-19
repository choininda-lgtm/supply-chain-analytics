WITH eligible_orders AS (
    SELECT
        order_id,
        CASE
            WHEN julianday(order_delivered_customer_date)
                 > julianday(order_estimated_delivery_date)
            THEN 'Late'
            ELSE 'On Time'
        END AS delivery_performance
    FROM vw_order_fulfillment
    WHERE order_status = 'delivered'
      AND order_purchase_timestamp IS NOT NULL
      AND order_delivered_carrier_date IS NOT NULL
      AND order_delivered_customer_date IS NOT NULL
      AND order_estimated_delivery_date IS NOT NULL
      AND julianday(order_delivered_carrier_date)
          >= julianday(order_purchase_timestamp)
      AND julianday(order_delivered_customer_date)
          >= julianday(order_delivered_carrier_date)
),

review_data AS (
    SELECT
        e.delivery_performance,
        r.order_id,
        r.review_score
    FROM eligible_orders e
    INNER JOIN stg_reviews r
        ON e.order_id = r.order_id
)

SELECT
    delivery_performance,
    COUNT(DISTINCT order_id) AS reviewed_orders,
    COUNT(*) AS total_review_records,
    ROUND(AVG(review_score), 2) AS average_review_score,

    SUM(CASE WHEN review_score = 1 THEN 1 ELSE 0 END) AS rating_1,
    SUM(CASE WHEN review_score = 2 THEN 1 ELSE 0 END) AS rating_2,
    SUM(CASE WHEN review_score = 3 THEN 1 ELSE 0 END) AS rating_3,
    SUM(CASE WHEN review_score = 4 THEN 1 ELSE 0 END) AS rating_4,
    SUM(CASE WHEN review_score = 5 THEN 1 ELSE 0 END) AS rating_5,

    ROUND(
        100.0 * SUM(CASE WHEN review_score <= 2 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS low_rating_pct,

    ROUND(
        100.0 * SUM(CASE WHEN review_score >= 4 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS high_rating_pct

FROM review_data
GROUP BY delivery_performance
ORDER BY delivery_performance;
