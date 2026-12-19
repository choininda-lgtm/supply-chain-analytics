DROP VIEW IF EXISTS vw_order_payment_coverage;

CREATE VIEW vw_order_payment_coverage AS
SELECT
    o.order_id,
    o.order_status,
    p.payment_record_count,
    p.total_payment_value,
    p.payment_methods,

    CASE
        WHEN p.order_id IS NULL THEN 1
        ELSE 0
    END AS missing_payment_record

FROM stg_orders o
LEFT JOIN vw_payment_summary p
    ON o.order_id = p.order_id;
