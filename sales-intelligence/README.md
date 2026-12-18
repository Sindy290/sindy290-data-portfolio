# Eastern Crest Retail

## Business objective
Revenue, gross margin and target attainment. This is a fictional company and an educational case study using original synthetic records, not actual business outcomes.

## Architecture
CSV sources → Python ETL → SQLite relational database → SQL analysis → static HTML dashboard.

## Data sources
- [products.csv](products.csv)
- [customers.csv](customers.csv)
- [sales.csv](sales.csv)
- [targets.csv](targets.csv)

## Reproduce locally
Requires Python 3.12 (standard library only).

```bash
cd sales-intelligence
python pipeline.py
```

The pipeline creates `sales.db`. Open it in a SQLite client and execute [analysis.sql](analysis.sql). 

From the repository root, run `python validate_projects.py` to validate all seven projects. Automated checks are configured in GitHub Actions; consult the run results for actual status.

## Dashboard
[View case study](https://sindy290.github.io/sindy290-data-portfolio/sales-intelligence/)

## Limitations
Synthetic assumptions are not evidence of real-world causality. The dashboard is a static snapshot. Production orchestration, live data feeds and Power BI are not implemented in this version.

## Power BI and Microsoft Fabric development lab

The [new Power BI lab](power-bi/) extends this existing synthetic retail dataset with a tested model export, DAX measures, relationship design, regional role rules, SQL analytics queries and deployment instructions. The actual Power BI report, Fabric deployment and security/performance testing are pending hands-on validation.
