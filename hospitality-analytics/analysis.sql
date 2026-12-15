-- Monthly occupancy, ADR and RevPAR
SELECT substr(date,1,7) month,ROUND(100.0*SUM(occupied)/SUM(available),2) occupancy_pct,ROUND(SUM(revenue)/NULLIF(SUM(occupied),0),2) adr,ROUND(SUM(revenue)/SUM(available),2) revpar FROM daily_performance GROUP BY 1;
-- Cancellation by booking channel
SELECT channel,COUNT(*) bookings,ROUND(100.0*AVG(status='Cancelled'),2) cancellation_pct FROM bookings GROUP BY channel;
-- Guest segment satisfaction
SELECT segment,COUNT(*) stays,ROUND(AVG(rating),2) satisfaction FROM bookings JOIN guests USING(guest_id) WHERE status='Stayed' GROUP BY segment;
-- Rolling seven-day revenue
SELECT date,revenue,AVG(revenue) OVER(ORDER BY date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) rolling_revenue FROM daily_performance;