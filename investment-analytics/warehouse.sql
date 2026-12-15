CREATE TABLE IF NOT EXISTS dim_date(date_key TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS dim_asset(asset_id INTEGER PRIMARY KEY,name TEXT,asset_class TEXT);
CREATE TABLE IF NOT EXISTS fact_asset_prices(date_key TEXT REFERENCES dim_date,asset_id INTEGER REFERENCES dim_asset,price_zar REAL,PRIMARY KEY(date_key,asset_id));
CREATE TABLE IF NOT EXISTS load_audit(run_id INTEGER PRIMARY KEY,loaded_at TEXT DEFAULT CURRENT_TIMESTAMP,source_rows INTEGER);
CREATE VIEW IF NOT EXISTS reporting_summary AS SELECT asset_id,MIN(price_zar) min_price,MAX(price_zar) max_price,COUNT(*) observations FROM fact_asset_prices GROUP BY asset_id;