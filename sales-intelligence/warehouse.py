"""Idempotent key-based warehouse load from the local sales database."""
import sqlite3
from pathlib import Path
P = Path(__file__).resolve().parent
if not (P / 'sales.db').exists():
    raise SystemExit('Run pipeline.py first')
with sqlite3.connect(P / 'warehouse.db') as db:
    db.executescript((P / 'warehouse.sql').read_text())
    db.execute('ATTACH DATABASE ? AS src', (str(P / 'sales.db'),))
    db.execute('BEGIN')
    db.execute('CREATE TEMP TABLE staging_sales AS SELECT * FROM src.sales_metrics')
    db.execute("INSERT INTO dim_date SELECT DISTINCT date, CAST(substr(date,1,4) AS INTEGER), CAST(substr(date,6,2) AS INTEGER), CAST(substr(date,9,2) AS INTEGER) FROM staging_sales WHERE 1 ON CONFLICT(date_key) DO NOTHING")
    db.execute("INSERT INTO dim_product SELECT product_id,category,unit_cost FROM src.products WHERE 1 ON CONFLICT(product_key) DO UPDATE SET category=excluded.category,unit_cost=excluded.unit_cost")
    db.execute("INSERT INTO dim_customer SELECT customer_id,region FROM src.customers WHERE 1 ON CONFLICT(customer_key) DO UPDATE SET region=excluded.region")
    db.execute("INSERT INTO dim_channel SELECT DISTINCT channel FROM staging_sales WHERE 1 ON CONFLICT(channel_key) DO NOTHING")
    source = db.execute('SELECT COUNT(*) FROM staging_sales').fetchone()[0]
    inserted = db.execute('SELECT COUNT(*) FROM staging_sales s LEFT JOIN fact_sales f USING(sale_id) WHERE f.sale_id IS NULL').fetchone()[0]
    db.execute("""INSERT INTO fact_sales SELECT sale_id,date,product_id,customer_id,channel,quantity,revenue,gross_profit FROM staging_sales WHERE 1
    ON CONFLICT(sale_id) DO UPDATE SET date_key=excluded.date_key,product_key=excluded.product_key,customer_key=excluded.customer_key,channel_key=excluded.channel_key,quantity=excluded.quantity,revenue=excluded.revenue,gross_profit=excluded.gross_profit""")
    db.execute("INSERT INTO fact_targets SELECT region,month,target_zar FROM src.targets WHERE 1 ON CONFLICT(region,month) DO UPDATE SET target_zar=excluded.target_zar")
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    actual = db.execute('SELECT SUM(f.revenue) FROM fact_sales f JOIN staging_sales s USING(sale_id)').fetchone()[0]
    expected = db.execute('SELECT SUM(revenue) FROM staging_sales').fetchone()[0]
    assert abs(actual-expected)<0.01
    db.execute('INSERT INTO load_audit(source_rows,inserted_rows,updated_rows) VALUES (?,?,?)',(source,inserted,source-inserted))
    print(f'Loaded {source} rows: {inserted} new, {source-inserted} existing')
