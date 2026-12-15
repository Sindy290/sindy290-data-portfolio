import pathlib, subprocess, sqlite3, sys, tempfile, shutil
ROOT = pathlib.Path(__file__).resolve().parent
PROJECTS = {"manufacturing-intelligence":["Manufacturing quality","manufacturing.db","batches",1200],"truck-fleet-analytics":["Truck fleet analytics","fleet.db","trip_economics",1800],"financial-analytics":["Credit risk","finance.db","repayments",12000],"investment-analytics":["Investment risk","investment.db","portfolio_returns",750],"hospitality-analytics":["Hotel revenue","hospitality.db","daily_performance",365],"sales-intelligence":["Retail sales","sales.db","sales_metrics",6000],"energy-analytics":["Solar generation","energy.db","energy_metrics",5475]}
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
        print('PASS:', title, flush=True)
