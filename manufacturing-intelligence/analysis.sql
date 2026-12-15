-- Quality and yield by production line
SELECT line, COUNT(*) AS batches,
 ROUND(100.0*SUM(CASE WHEN moisture_pct NOT BETWEEN min_moisture AND max_moisture THEN 1 ELSE 0 END)/COUNT(*),2) AS off_spec_pct,
 ROUND(100.0*(1-SUM(waste_kg)*1.0/SUM(produced_kg)),2) AS yield_pct
FROM batches JOIN grades USING(grade) GROUP BY line;
-- Compare grade changes with steady production
SELECT CASE WHEN change_minutes>0 THEN 'Change' ELSE 'Steady' END AS mode,
 COUNT(*) AS batches, ROUND(AVG(CASE WHEN moisture_pct NOT BETWEEN min_moisture AND max_moisture THEN 100.0 ELSE 0 END),2) AS off_spec_pct
FROM batches JOIN grades USING(grade) GROUP BY mode;
-- Monthly trend and rolling average
WITH monthly AS (SELECT substr(date,1,7) AS month,SUM(waste_kg) AS waste FROM batches GROUP BY 1)
SELECT *, AVG(waste) OVER(ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS rolling_waste FROM monthly;
