CREATE TABLE IF NOT EXISTS dim_date(date_key TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS dim_room(room_id INTEGER PRIMARY KEY,room_type TEXT,base_rate REAL);
CREATE TABLE IF NOT EXISTS dim_guest(guest_id INTEGER PRIMARY KEY,segment TEXT);
CREATE TABLE IF NOT EXISTS dim_channel(channel TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS fact_room_nights(date_key TEXT REFERENCES dim_date,room_id INTEGER REFERENCES dim_room,guest_id INTEGER REFERENCES dim_guest,channel TEXT REFERENCES dim_channel,occupied INTEGER,revenue REAL,PRIMARY KEY(date_key,room_id));
CREATE TABLE IF NOT EXISTS load_audit(run_id INTEGER PRIMARY KEY,loaded_at TEXT DEFAULT CURRENT_TIMESTAMP,source_rows INTEGER);
CREATE VIEW IF NOT EXISTS reporting_summary AS SELECT substr(date_key,1,7) month,AVG(occupied)*100 occupancy,SUM(revenue) revenue,SUM(revenue)/NULLIF(SUM(occupied),0) adr FROM fact_room_nights GROUP BY 1;