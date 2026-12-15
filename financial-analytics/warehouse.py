import sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent
if not (p/'finance.db').exists():
    raise SystemExit('Run pipeline.py first')
with sqlite3.connect(p/'warehouse.db') as db:
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript((p/'warehouse.sql').read_text())
    db.execute('ATTACH DATABASE ? AS src',(str(p/'finance.db'),))
    db.execute('BEGIN')
    for statement in ["CREATE TEMP TABLE staging_fact AS SELECT r.loan_id,r.month_number,l.customer_id,r.due_zar,r.paid_zar FROM src.repayments r JOIN src.loans l USING(loan_id)","DELETE FROM fact_repayments","DELETE FROM dim_loan","INSERT INTO dim_loan SELECT loan_id,principal_zar,term_months FROM src.loans","DELETE FROM dim_period","INSERT INTO dim_period SELECT DISTINCT month_number FROM src.repayments","DELETE FROM dim_customer","INSERT INTO dim_customer SELECT * FROM src.customers","INSERT INTO fact_repayments SELECT * FROM staging_fact"]:
        db.execute(statement)
    source=db.execute('SELECT COUNT(*) FROM staging_fact').fetchone()[0]
    assert source==12000
    assert db.execute('SELECT COUNT(*) FROM fact_repayments').fetchone()[0]==source
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    db.execute('INSERT INTO load_audit(source_rows) VALUES (?)',(source,))
    print('Warehouse loaded:',source)
