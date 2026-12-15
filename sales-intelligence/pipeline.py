import csv,sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent
with sqlite3.connect(':memory:') as db:
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript((p/'schema.sql').read_text())
    for table in ['products','customers','sales','targets']:
        with (p/(table+'.csv')).open(newline='') as f:
            reader=csv.reader(f)
            cols=next(reader)
            db.executemany('INSERT INTO '+table+' VALUES ('+','.join('?' for _ in cols)+')',reader)
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    assert db.execute('SELECT COUNT(*) FROM sales_metrics').fetchone()[0]==6000
    db.commit()
    with sqlite3.connect(p/'sales.db') as out:
        db.backup(out)
