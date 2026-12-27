-- Zippto Night Owl SQL reference (SQLite)
-- Q1: delivered orders after cleaning
SELECT COUNT(DISTINCT order_id) FROM cleaned_delivered_orders;
-- Q2: net GMV by city since launch
SELECT city_clean AS city, SUM(gmv)-SUM(refund_gmv) AS net_gmv
FROM delivered_orders_since_launch GROUP BY city_clean ORDER BY net_gmv DESC;
-- Q3: night share
SELECT 100.0*SUM(CASE WHEN period='Night' THEN 1 ELSE 0 END)/COUNT(*) AS night_share_pct
FROM delivered_orders_since_launch;
-- Q4: AOV by period
SELECT period, AVG(gmv) AS average_gmv FROM delivered_orders_since_launch GROUP BY period;
-- Q5: on-time percentage
SELECT period, 100.0*AVG(CASE WHEN on_time THEN 1.0 ELSE 0.0 END) AS on_time_pct
FROM delivered_orders_since_launch GROUP BY period;
-- Q6-Q7: use store_night_cost_allocation.csv / city_night_contribution_margin.csv
-- Q8: night repeat rate
SELECT 100.0*SUM(CASE WHEN n>=2 THEN 1 ELSE 0 END)/COUNT(*) FROM
 (SELECT customer_id, COUNT(DISTINCT order_id) n FROM delivered_orders_since_launch
  WHERE period='Night' GROUP BY customer_id);
-- Q9: refund rate
SELECT period, 100.0*SUM(refund_gmv)/SUM(gmv) AS refund_rate_pct
FROM delivered_orders_since_launch GROUP BY period;
