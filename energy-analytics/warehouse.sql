CREATE TABLE IF NOT EXISTS dim_date(date_key TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS dim_equipment(equipment_id INTEGER PRIMARY KEY,capacity_mw REAL);
CREATE TABLE IF NOT EXISTS dim_site(site_id INTEGER PRIMARY KEY,name TEXT,capacity_mw REAL);
CREATE TABLE IF NOT EXISTS fact_generation(date_key TEXT REFERENCES dim_date,equipment_id INTEGER REFERENCES dim_equipment,site_id INTEGER REFERENCES dim_site,expected REAL,actual REAL,downtime REAL,revenue REAL,PRIMARY KEY(date_key,equipment_id));
CREATE TABLE IF NOT EXISTS load_audit(run_id INTEGER PRIMARY KEY,loaded_at TEXT DEFAULT CURRENT_TIMESTAMP,source_rows INTEGER);
CREATE VIEW IF NOT EXISTS reporting_summary AS SELECT site_id,SUM(actual) actual,SUM(expected) expected,SUM(downtime) downtime FROM fact_generation GROUP BY site_id;