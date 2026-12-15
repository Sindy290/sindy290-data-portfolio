import csv,sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent
with sqlite3.connect(':memory:') as db:
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript((p/'schema.sql').read_text())
    for table in ['assets','portfolios','holdings','prices','benchmark']:
        with (p/(table+'.csv')).open(newline='') as f:
            reader=csv.reader(f)
            cols=next(reader)
            db.executemany('INSERT INTO '+table+' VALUES ('+','.join('?' for _ in cols)+')',reader)
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    assert not db.execute('SELECT portfolio_id FROM holdings GROUP BY portfolio_id HAVING ABS(SUM(weight)-1)>0.000001').fetchall()
    assert db.execute('SELECT COUNT(*) FROM portfolio_returns').fetchone()[0]==750
    db.commit()
    with sqlite3.connect(p/'investment.db') as out:
        db.backup(out)
