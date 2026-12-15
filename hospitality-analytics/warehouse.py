import sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent
if not (p/'hospitality.db').exists():
    raise SystemExit('Run pipeline.py first')
with sqlite3.connect(p/'warehouse.db') as db:
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript((p/'warehouse.sql').read_text())
    db.execute('ATTACH DATABASE ? AS src',(str(p/'hospitality.db'),))
    db.execute('BEGIN')
    for statement in ["CREATE TEMP TABLE staging_fact AS SELECT i.date,i.room_id,b.guest_id,b.channel,CASE WHEN b.status='Stayed' THEN 1 ELSE 0 END,CASE WHEN b.status='Stayed' THEN b.rate_zar ELSE 0 END FROM src.inventory i LEFT JOIN src.bookings b USING(date,room_id)","DELETE FROM fact_room_nights","DELETE FROM dim_date","INSERT INTO dim_date SELECT DISTINCT date FROM src.inventory","DELETE FROM dim_room","INSERT INTO dim_room SELECT * FROM src.rooms","DELETE FROM dim_guest","INSERT INTO dim_guest SELECT * FROM src.guests","DELETE FROM dim_channel","INSERT INTO dim_channel SELECT DISTINCT channel FROM src.bookings","INSERT INTO fact_room_nights SELECT * FROM staging_fact"]:
        db.execute(statement)
    source=db.execute('SELECT COUNT(*) FROM staging_fact').fetchone()[0]
    assert source==21900
    assert db.execute('SELECT COUNT(*) FROM fact_room_nights').fetchone()[0]==source
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    db.execute('INSERT INTO load_audit(source_rows) VALUES (?)',(source,))
    print('Warehouse loaded:',source)
