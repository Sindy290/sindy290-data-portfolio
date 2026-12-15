# MySQL 8 reference integration

Run pipeline.py and warehouse.py first. Install `mysql-connector-python`. Execute mysql_schema.sql using a MySQL account with schema creation privileges. Set MYSQL_HOST, MYSQL_USER and MYSQL_PASSWORD in your environment, then run mysql_load.py. Never commit credentials. The loader upserts the four dimensions and sales fact; targets and audit tables remain in SQLite. Use a dedicated empty database for the initial run. This is a local integration example, not a deployed or tested MySQL service.
