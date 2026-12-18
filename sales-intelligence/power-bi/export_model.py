"""Build deterministic, Power BI-ready CSVs from the existing retail source data."""
import csv
import datetime as dt
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "power-bi" / "model-data"

QUERIES = {
    "dim_month": """SELECT month || '-01' AS month_start, month AS month_label
                    FROM (SELECT DISTINCT month FROM targets UNION
                          SELECT DISTINCT substr(date,1,7) FROM sales)
                    ORDER BY month""",
    "dim_region": "SELECT region FROM (SELECT region FROM customers UNION SELECT region FROM targets) ORDER BY region",
    "dim_product": "SELECT product_id,category,unit_cost FROM products ORDER BY product_id",
    "dim_channel": "SELECT DISTINCT channel FROM sales ORDER BY channel",
    "fact_sales": """SELECT sale_id,date AS sale_date,substr(date,1,7)||'-01' AS month_start,
                      region,product_id,channel,quantity,ROUND(revenue,2) AS revenue,
                      ROUND(gross_profit,2) AS gross_profit FROM sales_metrics ORDER BY sale_id""",
    "fact_targets": """SELECT region,month||'-01' AS month_start,target_zar
                       FROM targets ORDER BY region,month""",
}

def build():
    with sqlite3.connect(":memory:") as db:
        db.execute("PRAGMA foreign_keys=ON")
        db.executescript((ROOT / "schema.sql").read_text())
        for table in ("products","customers","sales","targets"):
            with (ROOT / f"{table}.csv").open(newline="",encoding="utf-8") as f:
                reader = csv.reader(f)
                cols = next(reader)
                db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' for _ in cols)})",reader)
        assert not db.execute("PRAGMA foreign_key_check").fetchall()
        tables = {}
        for name, query in QUERIES.items():
            cursor = db.execute(query)
            tables[name] = ([c[0] for c in cursor.description], cursor.fetchall())
        rows = {name: [dict(zip(cols,row)) for row in values] for name,(cols,values) in tables.items()}
        assert len(rows["fact_sales"]) == 6000
        assert len(rows["fact_targets"]) == 48
        for name, key in (("dim_month","month_start"),("dim_region","region"),("dim_product","product_id"),("dim_channel","channel")):
            dimension = {r[key] for r in rows[name]}
            assert len(dimension) == len(rows[name]) and None not in dimension
            for fact in ("fact_sales","fact_targets"):
                if key in rows[fact][0]:
                    assert {r[key] for r in rows[fact]} <= dimension
        assert len({(r["month_start"],r["region"]) for r in rows["fact_targets"]}) == 48
        assert len({r["sale_id"] for r in rows["fact_sales"]}) == 6000
        for r in rows["fact_sales"]:
            assert dt.date.fromisoformat(r["sale_date"]).replace(day=1).isoformat() == r["month_start"]
        sales = rows["fact_sales"]
        targets = rows["fact_targets"]
        revenue = round(sum(r["revenue"] for r in sales),2)
        profit = round(sum(r["gross_profit"] for r in sales),2)
        target = round(sum(r["target_zar"] for r in targets),2)
        src_revenue, src_profit = db.execute("SELECT SUM(revenue),SUM(gross_profit) FROM sales_metrics").fetchone()
        assert abs(revenue-src_revenue)<0.01 and abs(profit-src_profit)<0.01
        assert target == db.execute("SELECT SUM(target_zar) FROM targets").fetchone()[0]
        regions = []
        for r in rows["dim_region"]:
            region = r["region"]
            rev = round(sum(x["revenue"] for x in sales if x["region"] == region),2)
            goal = round(sum(x["target_zar"] for x in targets if x["region"] == region),2)
            regions.append({"region":region,"revenue":rev,"target":goal,"attainment_pct":round(100*rev/goal,4)})
        summary = {"sales_rows":len(sales),"target_rows":len(targets),"revenue":revenue,
                   "gross_profit":profit,"gross_margin_pct":round(100*profit/revenue,4),
                   "target":target,"attainment_pct":round(100*revenue/target,4),
                   "regions":regions}
        OUT.mkdir(parents=True,exist_ok=True)
        for name,(cols,values) in tables.items():
            with (OUT/f"{name}.csv").open("w",newline="",encoding="utf-8") as f:
                writer = csv.writer(f,lineterminator="\n")
                writer.writerow(cols)
                writer.writerows(values)
        (OUT/"validation.json").write_text(json.dumps(summary,indent=2)+"\n")
        print(json.dumps(summary,indent=2))

if __name__ == "__main__":
    build()
