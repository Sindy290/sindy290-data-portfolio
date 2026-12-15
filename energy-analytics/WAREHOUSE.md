# Analytical warehouse

Run `python pipeline.py` then `python warehouse.py` in this directory. Query `SELECT * FROM reporting_summary;` in warehouse.db.

Fact: fact_generation, 5475 expected rows. Dimensions: dim_date, dim_equipment, dim_site. The loader stages source facts and refreshes the warehouse transactionally, preserving audit history. It is a full refresh, not CDC or incremental loading. All data is synthetic. 
