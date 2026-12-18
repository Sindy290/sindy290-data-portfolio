-- Fabric SQL analytics endpoint; use dbo schema in a non-schema-enabled Lakehouse.
-- KPI totals (compare with model-data/validation.json)
SELECT COUNT(*) AS sales_rows, SUM(revenue) AS revenue,
       SUM(gross_profit) AS gross_profit,
       SUM(gross_profit) / NULLIF(SUM(revenue),0) AS gross_margin
FROM dbo.retail_bi_fact_sales;

-- Preaggregate sales and targets separately at region/month grain.
-- Never join line-level sales to targets and then sum the repeated targets.
WITH actual AS (
    SELECT region,month_start,SUM(revenue) AS revenue,SUM(gross_profit) AS gross_profit
    FROM dbo.retail_bi_fact_sales
    GROUP BY region,month_start
), goals AS (
    SELECT region,month_start,SUM(target_zar) AS target
    FROM dbo.retail_bi_fact_targets GROUP BY region,month_start
)
SELECT g.region,g.month_start,COALESCE(a.revenue,0) AS revenue,
       COALESCE(a.gross_profit,0) AS gross_profit,g.target,
       COALESCE(a.revenue,0)-g.target AS variance,
       COALESCE(a.revenue,0)/NULLIF(g.target,0) AS attainment
FROM goals g LEFT JOIN actual a
ON a.region=g.region AND a.month_start=g.month_start
ORDER BY g.region,g.month_start;
