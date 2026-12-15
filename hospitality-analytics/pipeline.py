import csv,sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent
with sqlite3.connect(':memory:') as db:
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript((p/'schema.sql').read_text())
    for table in ['rooms','guests','inventory','bookings']:
        with (p/(table+'.csv')).open(newline='') as f:
            reader=csv.reader(f)
            cols=next(reader)
            db.executemany('INSERT INTO '+table+' VALUES ('+','.join('?' for _ in cols)+')',([v if v!='' else None for v in row] for row in reader))
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    assert db.execute('SELECT SUM(available) FROM daily_performance').fetchone()[0]==21900
    db.commit()
    with sqlite3.connect(p/'hospitality.db') as out:
        db.backup(out)
