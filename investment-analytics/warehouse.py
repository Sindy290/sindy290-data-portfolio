import sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent
if not (p/'investment.db').exists():
    raise SystemExit('Run pipeline.py first')
with sqlite3.connect(p/'warehouse.db') as db:
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript((p/'warehouse.sql').read_text())
    db.execute('ATTACH DATABASE ? AS src',(str(p/'investment.db'),))
    db.execute('BEGIN')
    for statement in ["CREATE TEMP TABLE staging_fact AS SELECT date,asset_id,price_zar FROM src.prices","DELETE FROM fact_asset_prices","DELETE FROM dim_date","INSERT INTO dim_date SELECT DISTINCT date FROM src.prices","DELETE FROM dim_asset","INSERT INTO dim_asset SELECT * FROM src.assets","INSERT INTO fact_asset_prices SELECT * FROM staging_fact"]:
        db.execute(statement)
    source=db.execute('SELECT COUNT(*) FROM staging_fact').fetchone()[0]
    assert source==3012
    assert db.execute('SELECT COUNT(*) FROM fact_asset_prices').fetchone()[0]==source
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    db.execute('INSERT INTO load_audit(source_rows) VALUES (?)',(source,))
    print('Warehouse loaded:',source)
