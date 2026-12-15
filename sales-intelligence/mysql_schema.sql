-- MySQL 8 reference schema: sales warehouse
CREATE DATABASE IF NOT EXISTS portfolio_sales;
USE portfolio_sales;
CREATE TABLE IF NOT EXISTS dim_date(date_key DATE PRIMARY KEY, year SMALLINT, month TINYINT, day TINYINT);
CREATE TABLE IF NOT EXISTS dim_product(product_key INT PRIMARY KEY, category VARCHAR(80), unit_cost DECIMAL(18,2));
CREATE TABLE IF NOT EXISTS dim_customer(customer_key INT PRIMARY KEY, region VARCHAR(80));
CREATE TABLE IF NOT EXISTS dim_channel(channel_key VARCHAR(40) PRIMARY KEY);
CREATE TABLE IF NOT EXISTS fact_sales(sale_id INT PRIMARY KEY,date_key DATE NOT NULL,product_key INT NOT NULL,customer_key INT NOT NULL,channel_key VARCHAR(40) NOT NULL,quantity INT NOT NULL CHECK(quantity>0),revenue DECIMAL(18,2) NOT NULL,gross_profit DECIMAL(18,2) NOT NULL,FOREIGN KEY(date_key) REFERENCES dim_date(date_key),FOREIGN KEY(product_key) REFERENCES dim_product(product_key),FOREIGN KEY(customer_key) REFERENCES dim_customer(customer_key),FOREIGN KEY(channel_key) REFERENCES dim_channel(channel_key));
CREATE OR REPLACE VIEW monthly_sales AS SELECT d.year,d.month,c.region,p.category,SUM(f.revenue) revenue,SUM(f.gross_profit) gross_profit,SUM(f.quantity) units FROM fact_sales f JOIN dim_date d ON d.date_key=f.date_key JOIN dim_customer c ON c.customer_key=f.customer_key JOIN dim_product p ON p.product_key=f.product_key GROUP BY d.year,d.month,c.region,p.category;
