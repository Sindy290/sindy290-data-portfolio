SELECT site_id,SUM(actual_mwh) actual_mwh,SUM(expected_mwh) expected_mwh,100*SUM(actual_mwh)/SUM(expected_mwh) attainment_pct,SUM(revenue_zar) revenue FROM energy_metrics GROUP BY site_id;
SELECT equipment_id,SUM(downtime_hours) downtime,DENSE_RANK() OVER(ORDER BY SUM(downtime_hours) DESC) downtime_rank FROM generation GROUP BY equipment_id;
WITH monthly AS (SELECT substr(date,1,7) month,SUM(actual_mwh) actual FROM generation GROUP BY 1) SELECT *,LAG(actual) OVER(ORDER BY month) prior_month FROM monthly;
SELECT equipment_id,SUM(cost_zar) maintenance_cost FROM maintenance GROUP BY equipment_id;