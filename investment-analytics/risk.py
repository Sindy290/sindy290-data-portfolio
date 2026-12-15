import sqlite3, math, statistics
from pathlib import Path
with sqlite3.connect(Path(__file__).resolve().parent/'investment.db') as db:
    for pid,name in db.execute('SELECT * FROM portfolios'):
        returns=[r[0] for r in db.execute('SELECT daily_return FROM portfolio_returns WHERE portfolio_id=? ORDER BY date',(pid,))]
        nav=peak=1
        drawdown=0
        for r in returns:
            nav*=1+r
            peak=max(peak,nav)
            drawdown=min(drawdown,nav/peak-1)
        print(name, 'return', round(100*(nav-1),2), 'volatility', round(100*statistics.stdev(returns)*math.sqrt(365),2), 'drawdown',round(100*drawdown,2))
