CREATE TABLE IF NOT EXISTS dim_date(date_key TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS dim_truck(truck_id INTEGER PRIMARY KEY,model_year INTEGER,capacity_tonnes INTEGER);
CREATE TABLE IF NOT EXISTS dim_driver(driver_id INTEGER PRIMARY KEY,experience_years INTEGER);
CREATE TABLE IF NOT EXISTS dim_route(route_id TEXT PRIMARY KEY,origin TEXT,destination TEXT,distance_km INTEGER);
CREATE TABLE IF NOT EXISTS fact_trips(trip_id INTEGER PRIMARY KEY,date_key TEXT REFERENCES dim_date,truck_id INTEGER REFERENCES dim_truck,driver_id INTEGER REFERENCES dim_driver,route_id TEXT REFERENCES dim_route,revenue REAL,contribution REAL,litres REAL,delay_minutes INTEGER);
CREATE TABLE IF NOT EXISTS load_audit(run_id INTEGER PRIMARY KEY,loaded_at TEXT DEFAULT CURRENT_TIMESTAMP,source_rows INTEGER);
CREATE VIEW IF NOT EXISTS reporting_summary AS SELECT route_id,SUM(revenue) revenue,SUM(contribution) contribution,SUM(litres) litres FROM fact_trips GROUP BY route_id;