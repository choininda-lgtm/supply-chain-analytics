SELECT
    COALESCE(
        product_category_english,
        'Unknown'
    ) AS product_category,

    COUNT(*) AS total_items,

    COUNT(DISTINCT order_id) AS total_orders,

    ROUND(SUM(price), 2) AS product_sales,

    ROUND(SUM(freight_value), 2) AS freight_value,

    ROUND(AVG(price), 2) AS avg_product_price,

    ROUND(
        100.0 * SUM(price) /
        NULLIF(
            (SELECT SUM(price)
             FROM vw_order_item_detail),
            0
        ), 2
    ) AS sales_contribution_pct

FROM vw_order_item_detail

GROUP BY product_category

ORDER BY product_sales DESC;
