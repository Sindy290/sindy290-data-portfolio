import csv, sqlite3
from pathlib import Path
ROOT=Path(__file__).resolve().parent
with sqlite3.connect(ROOT/'manufacturing.db') as db:
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript('DROP TABLE IF EXISTS batches; DROP TABLE IF EXISTS grades; CREATE TABLE grades(grade TEXT PRIMARY KEY, min_moisture REAL NOT NULL, max_moisture REAL NOT NULL); CREATE TABLE batches(batch_id INTEGER PRIMARY KEY,date TEXT NOT NULL,grade TEXT REFERENCES grades(grade),line INTEGER CHECK(line BETWEEN 1 AND 3),shift TEXT CHECK(shift IN ("Day","Night")),change_minutes INTEGER CHECK(change_minutes>=0),produced_kg INTEGER CHECK(produced_kg>0),moisture_pct REAL NOT NULL,waste_kg INTEGER CHECK(waste_kg BETWEEN 0 AND produced_kg));')
    for file,table,n in [('grades.csv','grades',3),('batches.csv','batches',9)]:
        with open(ROOT/file,newline='') as f:
            reader=csv.reader(f)
            next(reader)
            db.executemany('INSERT INTO '+table+' VALUES ('+','.join(['?']*n)+')',reader)
    assert db.execute('SELECT COUNT(*) FROM batches').fetchone()[0]==1200
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    print('Loaded 1200 batches; foreign key checks passed')
