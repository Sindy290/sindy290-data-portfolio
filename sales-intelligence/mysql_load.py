"""Load the local sales warehouse into a MySQL 8 instance."""
import os, sqlite3
from pathlib import Path
import mysql.connector
p=Path(__file__).resolve().parent
if not (p/'warehouse.db').exists():
    raise SystemExit('Run pipeline.py and warehouse.py first')
with sqlite3.connect(p/'warehouse.db') as src:
    conn=mysql.connector.connect(host=os.getenv('MYSQL_HOST','localhost'),user=os.environ['MYSQL_USER'],password=os.environ['MYSQL_PASSWORD'],database='portfolio_sales')
    try:
        cur=conn.cursor()
        for table in ['dim_date','dim_product','dim_customer','dim_channel','fact_sales']:
            rows=src.execute('SELECT * FROM '+table).fetchall()
            cols=[c[1] for c in src.execute('PRAGMA table_info('+table+')')]
            query='INSERT INTO '+table+' ('+','.join(cols)+') VALUES ('+','.join(['%s']*len(cols))+') ON DUPLICATE KEY UPDATE '+','.join(c+'=VALUES('+c+')' for c in cols)
            cur.executemany(query,rows)
        cur.execute('SELECT COUNT(*) FROM fact_sales')
        assert cur.fetchone()[0]==src.execute('SELECT COUNT(*) FROM fact_sales').fetchone()[0]
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
