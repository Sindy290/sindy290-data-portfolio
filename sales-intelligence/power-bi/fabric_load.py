# Run as a Fabric PySpark notebook cell, attached to a dedicated demo Lakehouse.
# Upload all six exported CSVs to Files/retail-bi first.
# The retail_bi_ prefix isolates this portfolio's demo tables.
from pyspark.sql import functions as F

schemas = {
    "dim_month": "month_start DATE, month_label STRING",
    "dim_region": "region STRING",
    "dim_product": "product_id INT, category STRING, unit_cost DECIMAL(19,2)",
    "dim_channel": "channel STRING",
    "fact_sales": "sale_id INT, sale_date DATE, month_start DATE, region STRING, product_id INT, channel STRING, quantity INT, revenue DECIMAL(19,2), gross_profit DECIMAL(19,2)",
    "fact_targets": "region STRING, month_start DATE, target_zar DECIMAL(19,2)",
}
frames = {}
for name, schema in schemas.items():
    df = (spark.read.option("header", "true").option("mode", "FAILFAST")
          .schema(schema).csv(f"Files/retail-bi/{name}.csv"))
    assert df.count() > 0, name
    for col in df.columns:
        assert df.filter(F.col(col).isNull()).limit(1).count() == 0, (name,col)
    frames[name] = df

assert frames["fact_sales"].count() == 6000
assert frames["fact_targets"].count() == 48
assert frames["fact_sales"].select("sale_id").distinct().count() == 6000
assert frames["fact_targets"].select("region","month_start").distinct().count() == 48
for dim, key in (("dim_month","month_start"),("dim_region","region"),
                 ("dim_product","product_id"),("dim_channel","channel")):
    d = frames[dim]
    assert d.select(key).distinct().count() == d.count()
    for fact in ("fact_sales","fact_targets"):
        if key in frames[fact].columns:
            assert not frames[fact].join(d.select(key),key,"left_anti").limit(1).count()

# Overwrites only the named demo tables; use an isolated Lakehouse.
for name, df in frames.items():
    df.write.format("delta").mode("overwrite").saveAsTable("retail_bi_"+name)

spark.sql("SELECT COUNT(*) AS sales_rows, SUM(revenue) AS revenue, SUM(gross_profit) AS profit FROM retail_bi_fact_sales").show()
spark.sql("SELECT COUNT(*) AS target_rows, SUM(target_zar) AS target FROM retail_bi_fact_targets").show()
