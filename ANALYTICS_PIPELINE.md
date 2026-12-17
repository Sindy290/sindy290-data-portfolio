# How the portfolio charts use Python and SQL

The visible website remains a static **GitHub Pages** site, so a small amount of HTML/CSS/JavaScript is still necessary for navigation and displaying the interactive charts. The underlying figures are prepared with **Python and SQLite SQL**, not by manual hard-coded values.

## Data flow

```text
Original synthetic CSVs
        ↓
Each project's pipeline.py (Python ingestion and validation)
        ↓
SQLite project database + SQL queries
        ↓
build_chart_data.py (SQL aggregations and Python formatting)
        ↓
<project>/chart-data.json
        ↓
Shared JavaScript chart renderer on GitHub Pages
```

## Which computations are performed?

| Industry | SQL / Python analytical output |
| --- | --- |
| Manufacturing | Exact off-specification batch counts by production line from grade moisture specifications |
| Truck logistics | Mean trip contribution, on-time rate and trip counts by route |
| Finance | Scheduled payments received versus unpaid instalments, grouped by customer credit score |
| Investment | SQL daily portfolio returns; Python-compounded performance against benchmark |
| Hospitality | Monthly occupancy = stayed room-nights / available room-nights |
| Sales | Monthly discounted revenue versus summed regional targets |
| Renewable energy | Annual expected versus actual MWh by site |

**All input datasets are synthetic.** Portfolio performance is based on fictional assets and simple daily-rebalancing assumptions. Financial values are not production forecasts or realised client results.

## Rebuild locally

Requires Python 3.12 and the Python standard library; no extra Python libraries are needed.

```bash
python validate_projects.py
python build_chart_data.py
```

The script processes one project at a time in a **temporary directory**, so local SQLite database files are not added to the repository. It writes seven reproducible `chart-data.json` files alongside the project pages.

## Automated quality checks

The [Portfolio data quality](.github/workflows/data-quality.yml) GitHub Actions workflow runs both the existing full pipeline/warehouse validation suite and the chart-data build. After all checks pass on the main branch, the workflow commits the generated JSON outputs for GitHub Pages. The website then reads those JSON files and renders the charts. If JSON hasn't yet been published or fails to load, the original chart implementation remains as a fallback.

The original website state is preserved in the branch:

`backup-before-python-sql-enhancement-2026-12-17`

The backup can be restored without manually reconstructing the previous website.

## Interpret the repository languages panel correctly

GitHub calculates that panel from detectable source bytes. **Excel and Power BI are separate tools, not GitHub Linguist programming-language categories.** The technical credibility of this portfolio comes from documented workflows, reproducible calculations, and tested code rather than any particular language percentage.
