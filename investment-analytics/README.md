# Cape Meridian Capital

## Business objective
Portfolio returns, volatility and drawdown. This is a fictional company and an educational case study using original synthetic records, not actual business outcomes.

## Architecture
CSV sources → Python ETL → SQLite relational database → SQL analysis → static HTML dashboard.

## Data sources
- [assets.csv](assets.csv)
- [portfolios.csv](portfolios.csv)
- [holdings.csv](holdings.csv)
- [prices.csv](prices.csv)
- [benchmark.csv](benchmark.csv)

## Reproduce locally
Requires Python 3.12 (standard library only).

```bash
cd investment-analytics
python pipeline.py
```

The pipeline creates `investment.db`. Open it in a SQLite client and execute [analysis.sql](analysis.sql). Run `python risk.py` for risk metrics.

From the repository root, run `python validate_projects.py` to validate all seven projects. Automated checks are configured in GitHub Actions; consult the run results for actual status.

## Dashboard
[View case study](https://sindy290.github.io/sindy290-data-portfolio/investment-analytics/)

## Limitations
Synthetic assumptions are not evidence of real-world causality. The dashboard is a static snapshot. Production orchestration, live data feeds and Power BI are not implemented in this version.
