# Karoo Freight Logistics

## Business objective
Truck route contribution, fuel and delivery performance. This is a fictional company and an educational case study using original synthetic records, not actual business outcomes.

## Architecture
CSV sources → Python ETL → SQLite relational database → SQL analysis → static HTML dashboard.

## Data sources
- [routes.csv](routes.csv)
- [trucks.csv](trucks.csv)
- [drivers.csv](drivers.csv)
- [customers.csv](customers.csv)
- [trips.csv](trips.csv)
- [fuel.csv](fuel.csv)
- [maintenance.csv](maintenance.csv)

## Reproduce locally
Requires Python 3.12 (standard library only).

```bash
cd truck-fleet-analytics
python pipeline.py
```

The pipeline creates `fleet.db`. Open it in a SQLite client and execute [analysis.sql](analysis.sql). 

From the repository root, run `python validate_projects.py` to validate all seven projects. Automated checks are configured in GitHub Actions; consult the run results for actual status.

## Dashboard
[View case study](https://sindy290.github.io/sindy290-data-portfolio/truck-fleet-analytics/)

## Limitations
Synthetic assumptions are not evidence of real-world causality. The dashboard is a static snapshot. Production orchestration, live data feeds and Power BI are not implemented in this version.
