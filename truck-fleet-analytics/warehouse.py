import sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent
if not (p/'fleet.db').exists():
    raise SystemExit('Run pipeline.py first')
with sqlite3.connect(p/'warehouse.db') as db:
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript((p/'warehouse.sql').read_text())
    db.execute('ATTACH DATABASE ? AS src',(str(p/'fleet.db'),))
    db.execute('BEGIN')
    for statement in ["CREATE TEMP TABLE staging_fact AS SELECT trip_id,date,truck_id,driver_id,route_id,revenue_zar,contribution,litres,delay_minutes FROM src.trip_economics","DELETE FROM fact_trips","DELETE FROM dim_date","INSERT INTO dim_date SELECT DISTINCT date FROM src.trips","DELETE FROM dim_truck","INSERT INTO dim_truck SELECT * FROM src.trucks","DELETE FROM dim_driver","INSERT INTO dim_driver SELECT * FROM src.drivers","DELETE FROM dim_route","INSERT INTO dim_route SELECT * FROM src.routes","INSERT INTO fact_trips SELECT * FROM staging_fact"]:
        db.execute(statement)
    source=db.execute('SELECT COUNT(*) FROM staging_fact').fetchone()[0]
    assert source==1800
    assert db.execute('SELECT COUNT(*) FROM fact_trips').fetchone()[0]==source
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    db.execute('INSERT INTO load_audit(source_rows) VALUES (?)',(source,))
    print('Warehouse loaded:',source)
