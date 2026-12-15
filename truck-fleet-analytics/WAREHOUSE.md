# Analytical warehouse

Run `python pipeline.py` then `python warehouse.py` in this directory. Query `SELECT * FROM reporting_summary;` in warehouse.db.

Fact: fact_trips, 1800 expected rows. Dimensions: dim_date, dim_truck, dim_driver, dim_route. The loader stages source facts and refreshes the warehouse transactionally, preserving audit history. It is a full refresh, not CDC or incremental loading. All data is synthetic. 
