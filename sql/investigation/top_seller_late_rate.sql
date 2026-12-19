SELECT
    seller_id,
    seller_city,
    seller_state,
    total_orders,
    total_items,
    total_sales_value,
    eligible_orders,
    late_orders,
    avg_delivery_days,
    late_delivery_rate
FROM vw_seller_performance
WHERE eligible_orders >= 30
ORDER BY late_delivery_rate DESC,
         eligible_orders DESC
LIMIT 20;
