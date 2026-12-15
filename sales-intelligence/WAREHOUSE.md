# Sales analytical warehouse

Run from this directory:

```bash
python pipeline.py
python warehouse.py
python warehouse.py
```

The warehouse uses a temporary staging table, four dimensions, a transaction-line fact, a separate monthly regional target fact, and a monthly reporting view. The second load should insert zero new sales keys. Existing keys are upserted; this is not CDC or a watermark-based incremental extract. Dimensions use Type 1 overwrite; source deletions are not propagated. Audit counts distinguish new and existing keys, not changed values. Revenue reconciliation and foreign key checks run before commit. All amounts are synthetic ZAR. SQLite is a local demonstration, not a deployed cloud warehouse.

Example: `SELECT * FROM monthly_sales;`
