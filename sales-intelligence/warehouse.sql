PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS dim_date(date_key TEXT PRIMARY KEY, year INTEGER, month INTEGER, day INTEGER);
CREATE TABLE IF NOT EXISTS dim_product(product_key INTEGER PRIMARY KEY, category TEXT, unit_cost REAL);
CREATE TABLE IF NOT EXISTS dim_customer(customer_key INTEGER PRIMARY KEY, region TEXT);
CREATE TABLE IF NOT EXISTS dim_channel(channel_key TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS fact_sales(sale_id INTEGER PRIMARY KEY,date_key TEXT NOT NULL REFERENCES dim_date,product_key INTEGER NOT NULL REFERENCES dim_product,customer_key INTEGER NOT NULL REFERENCES dim_customer,channel_key TEXT NOT NULL REFERENCES dim_channel,quantity INTEGER NOT NULL CHECK(quantity>0),revenue REAL NOT NULL,gross_profit REAL NOT NULL);
CREATE TABLE IF NOT EXISTS fact_targets(region TEXT,month TEXT,target_zar REAL,PRIMARY KEY(region,month));
CREATE TABLE IF NOT EXISTS load_audit(run_id INTEGER PRIMARY KEY,loaded_at TEXT DEFAULT CURRENT_TIMESTAMP,source_rows INTEGER,inserted_rows INTEGER,updated_rows INTEGER);
CREATE VIEW IF NOT EXISTS monthly_sales AS SELECT d.year,d.month,c.region,p.category,SUM(f.revenue) revenue,SUM(f.gross_profit) gross_profit,SUM(f.quantity) units FROM fact_sales f JOIN dim_date d ON d.date_key=f.date_key JOIN dim_customer c ON c.customer_key=f.customer_key JOIN dim_product p ON p.product_key=f.product_key GROUP BY 1,2,3,4;
