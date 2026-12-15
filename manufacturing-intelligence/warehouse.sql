CREATE TABLE IF NOT EXISTS dim_date(date_key TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS dim_line(line INTEGER PRIMARY KEY);
CREATE TABLE IF NOT EXISTS dim_grade(grade TEXT PRIMARY KEY,min_moisture REAL,max_moisture REAL);
CREATE TABLE IF NOT EXISTS dim_shift(shift TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS fact_production(batch_id INTEGER PRIMARY KEY,date_key TEXT REFERENCES dim_date,line INTEGER REFERENCES dim_line,grade TEXT REFERENCES dim_grade,shift TEXT REFERENCES dim_shift,produced_kg REAL,waste_kg REAL,off_spec INTEGER);
CREATE TABLE IF NOT EXISTS load_audit(run_id INTEGER PRIMARY KEY,loaded_at TEXT DEFAULT CURRENT_TIMESTAMP,source_rows INTEGER);
CREATE VIEW IF NOT EXISTS reporting_summary AS SELECT line,SUM(produced_kg) produced,SUM(waste_kg) waste,AVG(off_spec)*100 off_spec_pct FROM fact_production GROUP BY line;