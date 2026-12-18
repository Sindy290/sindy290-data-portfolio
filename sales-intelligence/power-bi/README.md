# Eastern Crest Retail — Power BI & Fabric development lab

**Status:** Local export and reconciliation tested. Desktop semantic model, report visuals, Fabric Lakehouse, Direct Lake, security, and Report Builder deployment require hands-on execution in Microsoft tools. These are templates and instructions, not a published Power BI dashboard or demonstrated Microsoft certification.

## Business brief

Commercial managers need monthly and regional reporting to identify revenue shortfalls and protect margin. The original fictional retailer's 2025 data is reused: 6,000 sales lines and 48 monthly regional targets.

## 1. Export and validate the data

From a clone of the portfolio repository, run:

```bash
cd sales-intelligence
python power-bi/export_model.py
```

This creates six CSVs in `power-bi/model-data` and a validation.json. The exporter verifies keys, join coverage, fact grains and reconciles revenue/profit to the original SQLite source. No extra Python packages are required.

Expected full-year values:

| Metric | Expected result |
|---|---:|
| Sales lines | 6,000 |
| Revenue | R14,100,788.20 |
| Gross profit | R4,858,601.20 |
| Gross margin | 34.4562% |
| Revenue target | R21,600,000.00 |
| Target attainment | 65.2814% |

## 2. Power Query and model (Power BI Desktop)

Create a new blank report, select Transform data, then Manage Parameters > New Parameter. Name it **ModelFolder**, set its type to Text and value to the absolute Windows folder path ending in model-data. Create a blank query named **LoadCsv** and paste the function in [power_query.m](power_query.m) into Advanced Editor. Create six additional blank queries, name them exactly as the table names below, and paste the matching expression in Advanced Editor (including leading equals if using the formula bar; omit it in Advanced Editor):

```powerquery
LoadCsv("dim_month", {{"month_start", type date}, {"month_label", type text}})
LoadCsv("dim_region", {{"region", type text}})
LoadCsv("dim_product", {{"product_id", Int64.Type}, {"category", type text}, {"unit_cost", Currency.Type}})
LoadCsv("dim_channel", {{"channel", type text}})
LoadCsv("fact_sales", {{"sale_id", Int64.Type}, {"sale_date", type date}, {"month_start", type date}, {"region", type text}, {"product_id", Int64.Type}, {"channel", type text}, {"quantity", Int64.Type}, {"revenue", Currency.Type}, {"gross_profit", Currency.Type}})
LoadCsv("fact_targets", {{"region", type text}, {"month_start", type date}, {"target_zar", Currency.Type}})
```

Close & Apply. Disable auto date/time for this file. In Model view remove any incorrect auto-detected relationships and create these six active, one-to-many, single-direction relationships:

| One (dimension) | Many (fact) | Key |
|---|---|---|
| dim_month | fact_sales | month_start |
| dim_month | fact_targets | month_start |
| dim_region | fact_sales | region |
| dim_region | fact_targets | region |
| dim_product | fact_sales | product_id |
| dim_channel | fact_sales | channel |

Sales grain: one sale line. Target grain: one region per month. Use dimension filters rather than columns from fact tables. Hide technical identifiers and fact relationship keys from report view; don't create a relationship between the two facts. The model intentionally exposes monthly, not daily, target attainment; no targets were allocated to categories or channels. Add the measures in [measures.dax](measures.dax), one at a time, checking totals against validation.json.

## 3. Develop interactive report pages

- **Executive overview:** Cards for Revenue, Gross Profit, Gross Margin %, Target Revenue and Target Attainment %. Month slicer from dim_month, region slicer from dim_region, monthly line chart with Revenue and Target Revenue, regional bar chart with Revenue and Target Revenue. Use a region/month matrix with Revenue Variance.
- **Product profitability:** Category bar charts for Revenue and Gross Profit, category-by-channel matrix with Margin %, Region and Month slicers. Do not display target attainment at product/channel grain.
- **Regional detail:** Region/month matrix with revenue, target, gap and attainment; enable drill-through by region. Apply currency (ZAR) and percentage formats and explanatory titles.

Use 16:9 canvas, readable labels, consistent colour for actuals and targets, and clear explanation that the data is synthetic. Save as Eastern-Crest-Retail.pbix.

## 4. Row-level security

Create static regional roles in Modeling > Manage roles. Filter the **dim_region** table, not either fact. Use one rule per role:

```dax
[region] = "Eastern Cape"
[region] = "Gauteng"
[region] = "KwaZulu-Natal"
[region] = "Western Cape"
```

In Desktop, use View as to test each role. Cards and matrix should show just that region, with a R5,400,000 annual target. Compare region totals to validation.json. Clear the role and test full totals. If publishing, assign only authorised users to each role and validate with Viewer identities; workspace Admin/Member/Contributor roles aren't restricted by RLS. Multiple roles can expand visibility. Do not expose any real client information. This is a demonstration of static RLS rules, not a production security design.

## 5. Microsoft Fabric extension

A Fabric-enabled workspace/capacity is required. Use a dedicated demo Lakehouse without schemas so the SQL samples use dbo. Attach a new PySpark notebook to that Lakehouse. Upload the six generated CSVs to Files/retail-bi. Paste and run [fabric_load.py](fabric_load.py) in the notebook; it checks data and creates six prefixed Delta tables. It overwrites these demo tables on repeat runs, so never run in a shared production Lakehouse. Check the SQL analytics endpoint using [queries.sql](queries.sql).

Create a separate semantic model over the six Delta tables; verify the configured Direct Lake storage mode and capacity support rather than assuming a connection uses Direct Lake. Rename the model tables to the names in the Desktop version or adjust DAX references. Recreate the relationships and measures, then verify security and totals independently. Keep the Desktop Import model as the fallback; the two are separate implementations, not a single report that silently switches modes.

## 6. Paginated report

Use Power BI Report Builder. Connect to the published retail semantic model with the required permissions. Create a dataset using the query designer; select region, month_label, Revenue, Gross Profit, Target Revenue and Target Attainment %. Create single-select parameters for region and month using the query designer's parameterised filters. Use a tablix grouped by region, repeated column headers, currency/percentage formatting, and a page footer with page number. Export PDF and verify that selected region and month totals match the interactive report.

See [paginated_dataset.dax](paginated_dataset.dax) for the unfiltered validation query. Use actual security identity and published-model security tests; report parameters alone aren't security. Do not publish before confirming authorised Viewer access.

## 7. Performance measurement and evidence

Use Power BI Desktop Performance Analyzer. Start recording and refresh visuals; save baseline durations for each visual. Reduce unnecessary columns/visuals, use simple SUM measures, limit high-cardinality filters and keep one-way dimension-to-fact relationships. Repeat with the same slicer selections and record measurements in the evidence checklist. Do not claim an improvement without observed before/after timing.

| Evidence | Status |
|---|---|
| Source-to-model totals and key reconciliation | Tested locally |
| Deterministic exported data (repeat run hashes) | Tested locally |
| Desktop model, report screenshots and DAX results | Pending |
| Regional RLS tests | Pending |
| Fabric Delta ingestion and SQL endpoint | Pending |
| Direct Lake model and mode verification | Pending |
| Paginated report PDF | Pending |
| Performance baseline and after-change measurements | Pending |

## Microsoft documentation

- [Load data into a Fabric Lakehouse with a notebook](https://learn.microsoft.com/fabric/data-engineering/lakehouse-notebook-load-data)
- [Delta tables in Fabric](https://learn.microsoft.com/fabric/data-engineering/lakehouse-and-delta-tables)
- [Power BI RLS](https://learn.microsoft.com/en-us/power-bi/enterprise/service-admin-rls)
- [Paginated report RLS considerations](https://learn.microsoft.com/en-us/power-bi/paginated-reports/paginated-reports-rls)
