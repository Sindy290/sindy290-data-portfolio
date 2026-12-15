import sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent
if not (p/'manufacturing.db').exists():
    raise SystemExit('Run pipeline.py first')
with sqlite3.connect(p/'warehouse.db') as db:
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript((p/'warehouse.sql').read_text())
    db.execute('ATTACH DATABASE ? AS src',(str(p/'manufacturing.db'),))
    db.execute('BEGIN')
    for statement in ["CREATE TEMP TABLE staging_fact AS SELECT b.batch_id,b.date,b.line,b.grade,b.shift,b.produced_kg,b.waste_kg,CASE WHEN b.moisture_pct NOT BETWEEN g.min_moisture AND g.max_moisture THEN 1 ELSE 0 END FROM src.batches b JOIN src.grades g USING(grade)","DELETE FROM fact_production","DELETE FROM dim_date","INSERT INTO dim_date SELECT DISTINCT date FROM src.batches","DELETE FROM dim_line","INSERT INTO dim_line SELECT DISTINCT line FROM src.batches","DELETE FROM dim_grade","INSERT INTO dim_grade SELECT * FROM src.grades","DELETE FROM dim_shift","INSERT INTO dim_shift SELECT DISTINCT shift FROM src.batches","INSERT INTO fact_production SELECT * FROM staging_fact"]:
        db.execute(statement)
    source=db.execute('SELECT COUNT(*) FROM staging_fact').fetchone()[0]
    assert source==1200
    assert db.execute('SELECT COUNT(*) FROM fact_production').fetchone()[0]==source
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    db.execute('INSERT INTO load_audit(source_rows) VALUES (?)',(source,))
    print('Warehouse loaded:',source)
