CREATE TABLE IF NOT EXISTS dim_loan(loan_id INTEGER PRIMARY KEY,principal REAL,term_months INTEGER);
CREATE TABLE IF NOT EXISTS dim_period(month_number INTEGER PRIMARY KEY);
CREATE TABLE IF NOT EXISTS dim_customer(customer_id INTEGER PRIMARY KEY,credit_score INTEGER,monthly_income REAL);
CREATE TABLE IF NOT EXISTS fact_repayments(loan_id INTEGER REFERENCES dim_loan,month_number INTEGER REFERENCES dim_period,customer_id INTEGER REFERENCES dim_customer,due REAL,paid REAL,PRIMARY KEY(loan_id,month_number));
CREATE TABLE IF NOT EXISTS load_audit(run_id INTEGER PRIMARY KEY,loaded_at TEXT DEFAULT CURRENT_TIMESTAMP,source_rows INTEGER);
CREATE VIEW IF NOT EXISTS reporting_summary AS SELECT month_number,SUM(due) due,SUM(paid) paid,SUM(due-paid) unpaid FROM fact_repayments GROUP BY month_number;