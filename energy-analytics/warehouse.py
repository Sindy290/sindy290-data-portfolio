import sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent
if not (p/'energy.db').exists():
    raise SystemExit('Run pipeline.py first')
with sqlite3.connect(p/'warehouse.db') as db:
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript((p/'warehouse.sql').read_text())
    db.execute('ATTACH DATABASE ? AS src',(str(p/'energy.db'),))
    db.execute('BEGIN')
    for statement in ["CREATE TEMP TABLE staging_fact AS SELECT date,equipment_id,site_id,expected_mwh,actual_mwh,downtime_hours,revenue_zar FROM src.energy_metrics","DELETE FROM fact_generation","DELETE FROM dim_date","INSERT INTO dim_date SELECT DISTINCT date FROM src.generation","DELETE FROM dim_equipment","INSERT INTO dim_equipment SELECT equipment_id,capacity_mw FROM src.equipment","DELETE FROM dim_site","INSERT INTO dim_site SELECT * FROM src.sites","INSERT INTO fact_generation SELECT * FROM staging_fact"]:
        db.execute(statement)
    source=db.execute('SELECT COUNT(*) FROM staging_fact').fetchone()[0]
    assert source==5475
    assert db.execute('SELECT COUNT(*) FROM fact_generation').fetchone()[0]==source
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    db.execute('INSERT INTO load_audit(source_rows) VALUES (?)',(source,))
    print('Warehouse loaded:',source)
