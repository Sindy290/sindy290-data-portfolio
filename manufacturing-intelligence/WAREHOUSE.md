# Analytical warehouse

Run `python pipeline.py` then `python warehouse.py` in this directory. Query `SELECT * FROM reporting_summary;` in warehouse.db.

Fact: fact_production, 1200 expected rows. Dimensions: dim_date, dim_line, dim_grade, dim_shift. The loader stages source facts and refreshes the warehouse transactionally, preserving audit history. It is a full refresh, not CDC or incremental loading. All data is synthetic. 
