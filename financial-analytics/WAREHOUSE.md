# Analytical warehouse

Run `python pipeline.py` then `python warehouse.py` in this directory. Query `SELECT * FROM reporting_summary;` in warehouse.db.

Fact: fact_repayments, 12000 expected rows. Dimensions: dim_loan, dim_period, dim_customer. The loader stages source facts and refreshes the warehouse transactionally, preserving audit history. It is a full refresh, not CDC or incremental loading. All data is synthetic. Month number is relative to the loan, not a calendar date.
