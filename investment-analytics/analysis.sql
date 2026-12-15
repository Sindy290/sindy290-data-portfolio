-- Asset allocation
SELECT portfolio_id,asset_class,ROUND(SUM(weight)*100,2) allocation_pct FROM holdings JOIN assets USING(asset_id) GROUP BY portfolio_id,asset_class;
-- Daily portfolio and benchmark returns
WITH b AS (SELECT date,index_level/LAG(index_level) OVER(ORDER BY date)-1 benchmark_return FROM benchmark)
SELECT p.*,b.benchmark_return,p.daily_return-b.benchmark_return active_return FROM portfolio_returns p JOIN b USING(date);
-- Rank daily performance
SELECT *,DENSE_RANK() OVER(PARTITION BY date ORDER BY daily_return DESC) rank FROM portfolio_returns;
