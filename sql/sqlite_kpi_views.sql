DROP VIEW IF EXISTS vw_executive_monthly_kpis;
CREATE VIEW vw_executive_monthly_kpis AS
WITH order_value AS (
    SELECT order_id, purchase_month, SUM(price) AS gmv
    FROM fact_order_items
    GROUP BY order_id, purchase_month
)
SELECT
    o.purchase_month,
    ROUND(SUM(v.gmv), 2) AS gmv,
    COUNT(DISTINCT o.order_id) AS orders,
    COUNT(DISTINCT o.customer_unique_id) AS active_customers,
    ROUND(SUM(v.gmv) / NULLIF(COUNT(DISTINCT o.order_id), 0), 2) AS average_order_value,
    ROUND(AVG(o.is_cancelled), 4) AS cancellation_rate,
    ROUND(AVG(o.is_late), 4) AS late_delivery_rate,
    ROUND(AVG(o.delivery_days), 2) AS average_delivery_days,
    ROUND(AVG(o.review_score), 2) AS average_review_score
FROM fact_orders o
LEFT JOIN order_value v ON o.order_id = v.order_id
GROUP BY o.purchase_month;

DROP VIEW IF EXISTS vw_seller_scorecard;
CREATE VIEW vw_seller_scorecard AS
SELECT
    seller_id,
    seller_state,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(price), 2) AS gmv,
    ROUND(AVG(is_late), 4) AS late_delivery_rate,
    ROUND(AVG(is_cancelled), 4) AS cancellation_rate,
    ROUND(AVG(review_score), 2) AS average_review_score,
    ROUND(AVG(freight_ratio), 4) AS average_freight_ratio
FROM fact_order_items
GROUP BY seller_id, seller_state;

DROP VIEW IF EXISTS vw_delivery_root_cause;
CREATE VIEW vw_delivery_root_cause AS
SELECT
    purchase_month,
    customer_state,
    seller_state,
    product_category_name_english AS product_category,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(AVG(is_late), 4) AS late_delivery_rate,
    ROUND(AVG(delivery_delay_days), 2) AS average_delay_days,
    ROUND(AVG(review_score), 2) AS average_review_score
FROM fact_order_items
GROUP BY purchase_month, customer_state, seller_state, product_category_name_english;

