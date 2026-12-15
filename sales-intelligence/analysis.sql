-- Category profitability
SELECT category,SUM(revenue) revenue,SUM(gross_profit) profit,100*SUM(gross_profit)/NULLIF(SUM(revenue),0) margin_pct FROM sales_metrics GROUP BY category;
-- Regional monthly target attainment
WITH actual AS (SELECT region,substr(date,1,7) month,SUM(revenue) revenue FROM sales_metrics GROUP BY 1,2)
SELECT t.*,COALESCE(a.revenue,0) actual,100*COALESCE(a.revenue,0)/target_zar attainment_pct FROM targets t LEFT JOIN actual a USING(region,month);
-- Customer value ranking
WITH totals AS (SELECT customer_id,COUNT(*) purchases,SUM(revenue) spend FROM sales_metrics GROUP BY customer_id)
SELECT *,DENSE_RANK() OVER(ORDER BY spend DESC) customer_rank FROM totals;
-- Monthly revenue and prior month comparison
WITH monthly AS (SELECT substr(date,1,7) month,SUM(revenue) revenue FROM sales_metrics GROUP BY 1)
SELECT *,LAG(revenue) OVER(ORDER BY month) prior_month FROM monthly;