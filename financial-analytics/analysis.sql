-- Risk segmentation
WITH risk AS (SELECT p.*,CASE WHEN credit_score<580 THEN 'Lower' WHEN credit_score<700 THEN 'Middle' ELSE 'Higher' END band FROM loan_performance p JOIN customers USING(customer_id))
SELECT band,COUNT(*) loans,ROUND(SUM(arrears),2) arrears_zar,ROUND(100.0*SUM(paid)/SUM(due),2) collection_pct FROM risk GROUP BY band;
-- Monthly collection trends
SELECT month_number,SUM(due_zar) due,SUM(paid_zar) paid,ROUND(100.0*SUM(paid_zar)/SUM(due_zar),2) collection_pct FROM repayments GROUP BY month_number;
-- Rank loans by arrears
SELECT loan_id,arrears,DENSE_RANK() OVER(ORDER BY arrears DESC) risk_rank FROM loan_performance;
