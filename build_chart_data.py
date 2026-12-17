"""Build seven chart-data.json files from project SQLite pipelines and SQL queries."""
import calendar
import json
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATABASES = {
    "manufacturing-intelligence": "manufacturing.db",
    "truck-fleet-analytics": "fleet.db",
    "financial-analytics": "finance.db",
    "investment-analytics": "investment.db",
    "hospitality-analytics": "hospitality.db",
    "sales-intelligence": "sales.db",
    "energy-analytics": "energy.db",
}
MONTHS = [calendar.month_abbr[i] for i in range(1, 13)]


def rows(db, sql):
    return [dict(r) for r in db.execute(sql)]


def calculate(folder, db):
    if folder == "manufacturing-intelligence":
        q = """SELECT b.line, COUNT(*) batches,
          SUM(CASE WHEN b.moisture_pct NOT BETWEEN g.min_moisture
                   AND g.max_moisture THEN 1 ELSE 0 END) off_spec
          FROM batches b JOIN grades g USING(grade)
          GROUP BY b.line ORDER BY off_spec DESC"""
        result = rows(db, q)
        assert sum(r["batches"] for r in result) == 1200
        return {"items": [{"name": f"Line {r['line']}", "v": r["off_spec"],
                           "label": str(r["off_spec"])} for r in result]}
    if folder == "truck-fleet-analytics":
        q = """SELECT r.origin, r.destination, COUNT(*) n,
          ROUND(100.0*AVG(CASE WHEN t.delay_minutes=0 THEN 1.0 ELSE 0 END),2) on_time,
          ROUND(AVG(t.contribution),2) contribution
          FROM trip_economics t JOIN routes r USING(route_id)
          GROUP BY t.route_id ORDER BY t.route_id"""
        result = rows(db, q)
        assert sum(r["n"] for r in result) == 1800
        abbr = {"Gqeberha": "GQE", "Johannesburg": "JHB",
                "Cape Town": "CPT", "Durban": "DUR", "East London": "EL"}
        return {"points": [{"short": abbr[r["origin"]] + "–" + abbr[r["destination"]],
                            "on": r["on_time"], "v": r["contribution"], "n": r["n"]}
                           for r in result]}
    if folder == "financial-analytics":
        q = """SELECT CASE WHEN c.credit_score<580 THEN 'Lower'
                 WHEN c.credit_score<700 THEN 'Middle' ELSE 'Higher' END band,
                 ROUND(SUM(r.paid_zar),2) paid,
                 ROUND(SUM(r.due_zar-r.paid_zar),2) unpaid
          FROM repayments r JOIN loans l USING(loan_id)
          JOIN customers c USING(customer_id) GROUP BY band"""
        lookup = {r["band"]: r for r in rows(db, q)}
        assert set(lookup) == {"Lower", "Middle", "Higher"}
        return {"groups": [lookup[k] for k in ("Lower", "Middle", "Higher")]}
    if folder == "investment-analytics":
        portfolios = rows(db, "SELECT portfolio_id,name FROM portfolios ORDER BY portfolio_id")
        returns = rows(db, "SELECT date,portfolio_id,daily_return FROM portfolio_returns ORDER BY date,portfolio_id")
        series = []
        for p in portfolios:
            nav, values = 1.0, []
            for r in returns:
                if r["portfolio_id"] == p["portfolio_id"]:
                    nav *= 1+r["daily_return"]
                    values.append({"name": r["date"][5:], "v": round((nav-1)*100,6)})
            assert len(values) >= 200
            series.append({"name": p["name"], "values": values})
        benchmark = rows(db, "SELECT date,index_level FROM benchmark ORDER BY date")
        start = benchmark[0]["index_level"]
        series.append({"name": "Benchmark", "values": [
            {"name": r["date"][5:], "v": round((r["index_level"]/start-1)*100,6)}
            for r in benchmark[1:]]})
        assert len({len(x["values"]) for x in series}) == 1
        return {"series": series}
    if folder == "hospitality-analytics":
        q = """SELECT substr(date,1,7) month,
          ROUND(100.0*SUM(occupied)/SUM(available),6) pct
          FROM daily_performance GROUP BY month ORDER BY month"""
        data = rows(db, q)
        assert len(data) == 12
        return {"series": [{"name": "Occupancy", "values": [
            {"name": MONTHS[i], "v": r["pct"]} for i,r in enumerate(data)]}]}
    if folder == "sales-intelligence":
        actual = rows(db, """SELECT substr(date,1,7) month,
          ROUND(SUM(revenue),2) value FROM sales_metrics GROUP BY month ORDER BY month""")
        target = rows(db, """SELECT month,ROUND(SUM(target_zar),2) value
          FROM targets GROUP BY month ORDER BY month""")
        assert len(actual) == len(target) == 12
        assert [r["month"] for r in actual] == [r["month"] for r in target]
        return {"months": MONTHS, "actual": [r["value"] for r in actual],
                "target": [r["value"] for r in target]}
    if folder == "energy-analytics":
        q = """SELECT s.name,ROUND(SUM(e.expected_mwh),6) expected,
          ROUND(SUM(e.actual_mwh),6) actual
          FROM energy_metrics e JOIN sites s USING(site_id)
          GROUP BY s.site_id ORDER BY s.site_id"""
        data = rows(db, q)
        assert len(data) == 3
        return {"groups": data}
    raise ValueError(folder)


def build():
    for folder, database in DATABASES.items():
        with tempfile.TemporaryDirectory() as tmp:
            working = Path(tmp)/folder
            shutil.copytree(ROOT/folder, working,
                            ignore=shutil.ignore_patterns("*.db","*.sqlite","__pycache__"))
            subprocess.run([sys.executable, str(working/"pipeline.py")],
                           check=True, capture_output=True, text=True)
            with sqlite3.connect(working/database) as db:
                db.row_factory = sqlite3.Row
                assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
                assert not db.execute("PRAGMA foreign_key_check").fetchall()
                payload = {"project": folder,
                           "source": "Python and SQL from original synthetic datasets",
                           **calculate(folder,db)}
        output = ROOT/folder/"chart-data.json"
        output.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
        print("CHART DATA PASS:",folder,flush=True)


if __name__ == "__main__":
    build()
