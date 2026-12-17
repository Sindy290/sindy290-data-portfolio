# Sindy Jwili | Data Analytics & Data Engineering Portfolio

[![Portfolio data quality](https://github.com/Sindy290/sindy290-data-portfolio/actions/workflows/data-quality.yml/badge.svg)](https://github.com/Sindy290/sindy290-data-portfolio/actions/workflows/data-quality.yml)

**Core tools and skills**

![SQL](https://img.shields.io/badge/SQL-Database%20Queries-4479A1?style=for-the-badge&logo=sqlite&logoColor=white) ![Microsoft Excel](https://img.shields.io/badge/Microsoft%20Excel-Spreadsheets-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-Reporting-F2C811?style=for-the-badge&logo=powerbi&logoColor=111111) ![Python](https://img.shields.io/badge/Python-Data%20Pipelines-3776AB?style=for-the-badge&logo=python&logoColor=white)

**Manufacturing laboratory analyst developing a career in data analytics, business intelligence and data engineering.** I use operational context, data preparation, SQL, Python and reporting to turn evidence into practical decisions.

**[Explore my live portfolio](https://sindy290.github.io/sindy290-data-portfolio/)** · **[Download my latest CV](./Sindy-Jwili-CV.pdf)** · **[LinkedIn](https://www.linkedin.com/in/sindy-jwili-130b45238)**

> **Portfolio transparency:** The seven featured case studies use original **synthetic datasets** and fictional businesses. Their findings, scenarios and financial estimates are illustrative; they are not results from real client engagements.

## Featured projects

| Industry | Business question | Case study |
| --- | --- | --- |
| Manufacturing | Where are off-specification batches and material waste concentrated? | [Manufacturing intelligence](./manufacturing-intelligence/) |
| Truck logistics | Which truck routes balance contribution and reliable delivery? | [Fleet analytics](./truck-fleet-analytics/) |
| Finance | How do collections and unpaid instalments vary by credit-score band? | [Loan analytics](./financial-analytics/) |
| Investment | How do portfolios compare on growth, volatility and risk? | [Portfolio analytics](./investment-analytics/) |
| Hospitality | What drives hotel occupancy, seasonality and room revenue? | [Hotel analytics](./hospitality-analytics/) |
| Sales | Why is revenue below target, and where should managers focus? | [Sales intelligence](./sales-intelligence/) |
| Renewable energy | Which sites are below expected solar generation? | [Energy analytics](./energy-analytics/) |

Each case study includes an accessible **business narrative**, original CSV datasets, SQL queries, Python pipeline and database files, an interactive chart, scenario analysis and warehouse documentation.

## Technical capabilities

- **Analytics:** data preparation, validation, exploration, KPI design, trend analysis, business recommendations
- **SQL:** SQLite, relational joins, aggregations, CTEs, window functions
- **Python and data engineering:** CSV ingestion, repeatable pipelines, database integrity checks, dimensional modelling
- **Reporting:** interactive web visualisations, Excel and Power BI skills

## Repository layout

```text
├── index.html                    # GitHub Pages homepage
├── Sindy-Jwili-CV.pdf            # Current CV
├── case-study-charts.css         # Shared visualisation styling
├── case-study-visuals.js         # Industry-specific charts
├── data-explorer.js              # CSV explorer
├── validate_projects.py          # Pipeline and warehouse test suite
├── .github/workflows/            # Automated GitHub Actions checks
├── manufacturing-intelligence/
├── truck-fleet-analytics/
├── financial-analytics/
├── investment-analytics/
├── hospitality-analytics/
├── sales-intelligence/
├── energy-analytics/
└── archive/                      # Earlier projects and CV versions
```

## Python + SQL as the chart calculation layer

The seven case-study charts are now prepared from **SQL queries and Python**, rather than relying on client-side CSV calculations. The original responsive website layout and chart interactions are preserved. The site retains lightweight HTML/CSS/JavaScript purely for presentation, which is required by GitHub Pages. The workflow produces per-project `chart-data.json` files after passing data-quality checks, with the previous chart renderer retained as a safe fallback.

**[See the complete data-flow and rebuild instructions](./ANALYTICS_PIPELINE.md)**

## Reproduce the pipeline tests

Install **Python 3.12** and clone the repository:

```bash
git clone https://github.com/Sindy290/sindy290-data-portfolio.git
cd sindy290-data-portfolio
python validate_projects.py
```

The validator runs each project pipeline and warehouse loader twice and checks expected row counts, SQLite integrity, foreign keys, reporting views and analytical SQL. Results are published under [GitHub Actions — Portfolio data quality](https://github.com/Sindy290/sindy290-data-portfolio/actions/workflows/data-quality.yml).

To test one case study:

```bash
cd manufacturing-intelligence
python pipeline.py
python warehouse.py
```

Python creates local SQLite database files during pipeline execution. The repository's `.gitignore` prevents newly generated databases and temporary files from being accidentally committed.

## Previous projects

My earlier **coffee-shop Excel, SQL/Python, Power BI and written case-study** projects are preserved in the [archive](./archive/). Older CV versions are archived separately. These are previous learning projects and are not part of the seven current synthetic-industry case studies.

## Get in touch

- [LinkedIn](https://www.linkedin.com/in/sindy-jwili-130b45238)
- [Email](mailto:Sindyjwili@gmail.com)
- [Live portfolio](https://sindy290.github.io/sindy290-data-portfolio/)
