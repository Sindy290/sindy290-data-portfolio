import pathlib, subprocess, sqlite3, sys, tempfile, shutil
ROOT = pathlib.Path(__file__).resolve().parent
PROJECTS = {"manufacturing-intelligence":["Manufacturing quality","manufacturing.db","batches",1200],"truck-fleet-analytics":["Truck fleet analytics","fleet.db","trip_economics",1800],"financial-analytics":["Credit risk","finance.db","repayments",12000],"investment-analytics":["Investment risk","investment.db","portfolio_returns",750],"hospitality-analytics":["Hotel revenue","hospitality.db","daily_performance",365],"sales-intelligence":["Retail sales","sales.db","sales_metrics",6000],"energy-analytics":["Solar generation","energy.db","energy_metrics",5475]}
WAREHOUSES = {"manufacturing-intelligence":["fact_production",1200],"truck-fleet-analytics":["fact_trips",1800],"financial-analytics":["fact_repayments",12000],"investment-analytics":["fact_asset_prices",3012],"hospitality-analytics":["fact_room_nights",21900],"sales-intelligence":["fact_sales",6000],"energy-analytics":["fact_generation",5475]}
for folder, (title, database, relation, count) in PROJECTS.items():
    with tempfile.TemporaryDirectory() as tmp:
        dest = pathlib.Path(tmp) / folder
        shutil.copytree(ROOT / folder, dest)
        for attempt in range(2):
            subprocess.run([sys.executable, str(dest / 'pipeline.py')], check=True)
            with sqlite3.connect(dest / database) as db:
                assert db.execute('PRAGMA integrity_check').fetchone() == ('ok',), folder
                assert not db.execute('PRAGMA foreign_key_check').fetchall(), folder
                assert db.execute('SELECT COUNT(*) FROM ' + relation).fetchone()[0] == count, folder
                sql = (dest / 'analysis.sql').read_text()
                statement = ''
                for line in sql.splitlines(keepends=True):
                    statement += line
                    if sqlite3.complete_statement(statement):
                        db.execute(statement).fetchall()
                        statement = ''
                assert not statement.strip(), folder
        if (dest / 'risk.py').exists():
            subprocess.run([sys.executable, str(dest / 'risk.py')], check=True)
        for attempt in range(2):
            subprocess.run([sys.executable, str(dest / 'warehouse.py')], check=True)
            with sqlite3.connect(dest / 'warehouse.db') as wh:
                assert wh.execute('PRAGMA integrity_check').fetchone() == ('ok',), folder
                assert not wh.execute('PRAGMA foreign_key_check').fetchall(), folder
                fact, expected = WAREHOUSES[folder]
                assert wh.execute('SELECT COUNT(*) FROM ' + fact).fetchone()[0] == expected, folder
                view = 'monthly_sales' if folder == 'sales-intelligence' else 'reporting_summary'
                assert wh.execute('SELECT COUNT(*) FROM ' + view).fetchone()[0] > 0, folder
                if folder == 'sales-intelligence' and attempt == 1:
                    assert wh.execute('SELECT inserted_rows FROM load_audit ORDER BY run_id DESC LIMIT 1').fetchone()[0] == 0
        print('WAREHOUSE PASS:', title, flush=True)
        print('PASS:', title, flush=True)
