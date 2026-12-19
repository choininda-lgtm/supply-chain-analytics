DROP VIEW IF EXISTS vw_order_fulfillment;
DROP VIEW IF EXISTS vw_order_item_detail;
DROP VIEW IF EXISTS vw_payment_summary;
DROP VIEW IF EXISTS vw_review_summary;

-- 1. ORDER FULFILLMENT: one row per order
CREATE VIEW vw_order_fulfillment AS
SELECT
    o.order_id,
    o.customer_id,
    c.customer_unique_id,
    c.customer_city,
    c.customer_state,
    o.order_status,
    o.order_purchase_timestamp,
    o.order_approved_at,
    o.order_delivered_carrier_date,
    o.order_delivered_customer_date,
    o.order_estimated_delivery_date,

    CASE
        WHEN o.order_status = 'delivered'
         AND o.order_delivered_customer_date IS NOT NULL
         AND julianday(o.order_delivered_customer_date)
             >= julianday(o.order_purchase_timestamp)
        THEN ROUND(
            julianday(o.order_delivered_customer_date)
            - julianday(o.order_purchase_timestamp), 2
        )
        ELSE NULL
    END AS delivery_days,

    CASE
        WHEN o.order_status = 'delivered'
         AND o.order_delivered_customer_date IS NOT NULL
         AND o.order_estimated_delivery_date IS NOT NULL
         AND julianday(o.order_delivered_customer_date)
             >= julianday(o.order_purchase_timestamp)
        THEN
            CASE
                WHEN julianday(o.order_delivered_customer_date)
                     > julianday(o.order_estimated_delivery_date)
                THEN 1
                ELSE 0
            END
        ELSE NULL
    END AS is_late_delivery,

    CASE
        WHEN o.order_delivered_carrier_date IS NOT NULL
         AND julianday(o.order_delivered_carrier_date)
             < julianday(o.order_purchase_timestamp)
        THEN 1 ELSE 0
    END AS carrier_before_purchase_flag,

    CASE
        WHEN o.order_delivered_customer_date IS NOT NULL
         AND o.order_delivered_carrier_date IS NOT NULL
         AND julianday(o.order_delivered_customer_date)
             < julianday(o.order_delivered_carrier_date)
        THEN 1 ELSE 0
    END AS customer_before_carrier_flag,

    CASE
        WHEN o.order_status = 'delivered'
         AND o.order_delivered_customer_date IS NULL
        THEN 1 ELSE 0
    END AS missing_delivery_date_flag

FROM stg_orders o
LEFT JOIN stg_customers c
    ON o.customer_id = c.customer_id;


-- 2. ORDER ITEM DETAIL: one row per order item
CREATE VIEW vw_order_item_detail AS
SELECT
    oi.order_id,
    oi.order_item_id,
    o.order_status,
    o.order_purchase_timestamp,
    oi.product_id,
    p.product_category_name,
    COALESCE(
        t.product_category_name_english,
        p.product_category_name
    ) AS product_category_english,
    oi.seller_id,
    s.seller_city,
    s.seller_state,
    oi.shipping_limit_date,
    oi.price,
    oi.freight_value,
    ROUND(oi.price + oi.freight_value, 2) AS item_total_value

FROM stg_order_items oi
LEFT JOIN stg_orders o
    ON oi.order_id = o.order_id
LEFT JOIN stg_products p
    ON oi.product_id = p.product_id
LEFT JOIN stg_category_translation t
    ON p.product_category_name = t.product_category_name
LEFT JOIN stg_sellers s
    ON oi.seller_id = s.seller_id;


-- 3. PAYMENT SUMMARY: one row per order
CREATE VIEW vw_payment_summary AS
SELECT
    order_id,
    COUNT(*) AS payment_record_count,
    ROUND(SUM(payment_value), 2) AS total_payment_value,
    GROUP_CONCAT(DISTINCT payment_type) AS payment_methods,
    SUM(invalid_installment_count) AS invalid_installment_records

FROM stg_payments
GROUP BY order_id;


-- 4. REVIEW SUMMARY: one row per order
CREATE VIEW vw_review_summary AS
SELECT
    order_id,
    COUNT(*) AS review_record_count,
    ROUND(AVG(review_score), 2) AS average_review_score,
    SUM(has_review_comment) AS reviews_with_comments,
    SUM(CASE WHEN has_review_comment = 0 THEN 1 ELSE 0 END)
        AS reviews_without_comments

FROM stg_reviews
GROUP BY order_id;
