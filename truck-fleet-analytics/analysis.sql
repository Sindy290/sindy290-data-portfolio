-- Route contribution and fuel efficiency
SELECT route_id,COUNT(*) trips,ROUND(SUM(contribution),2) contribution_zar,ROUND(SUM(litres)*100/SUM(km),2) litres_per_100km,ROUND(100.0*AVG(delay_minutes=0),2) on_time_pct FROM trip_economics GROUP BY route_id;
-- Truck ranking
WITH totals AS (SELECT truck_id,SUM(contribution) contribution FROM trip_economics GROUP BY truck_id) SELECT *,DENSE_RANK() OVER(ORDER BY contribution DESC) rank FROM totals;
-- Driver delivery performance (not adjusted for route mix)
SELECT driver_id,COUNT(*) trips,ROUND(100.0*AVG(delay_minutes=0),2) on_time_pct FROM trip_economics GROUP BY driver_id;
