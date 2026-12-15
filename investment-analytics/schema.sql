CREATE TABLE assets(asset_id INTEGER PRIMARY KEY,name TEXT NOT NULL,asset_class TEXT NOT NULL);
CREATE TABLE portfolios(portfolio_id INTEGER PRIMARY KEY,name TEXT NOT NULL);
CREATE TABLE holdings(portfolio_id INTEGER REFERENCES portfolios,asset_id INTEGER REFERENCES assets,weight REAL NOT NULL CHECK(weight>0 AND weight<=1),PRIMARY KEY(portfolio_id,asset_id));
CREATE TABLE prices(date TEXT,asset_id INTEGER REFERENCES assets,price_zar REAL NOT NULL CHECK(price_zar>0),PRIMARY KEY(date,asset_id));
CREATE TABLE benchmark(date TEXT PRIMARY KEY,index_level REAL NOT NULL CHECK(index_level>0));
CREATE VIEW asset_returns AS WITH p AS (SELECT *,LAG(price_zar) OVER(PARTITION BY asset_id ORDER BY date) previous FROM prices) SELECT date,asset_id,price_zar/previous-1 AS daily_return FROM p WHERE previous IS NOT NULL;
CREATE VIEW portfolio_returns AS SELECT date,portfolio_id,SUM(weight*daily_return) daily_return FROM asset_returns JOIN holdings USING(asset_id) GROUP BY date,portfolio_id;