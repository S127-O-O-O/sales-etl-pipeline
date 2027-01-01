CREATE DATABASE IF NOT EXISTS retail_etl;
USE retail_etl;

CREATE TABLE IF NOT EXISTS clean_sales (
    order_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    product VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    quantity INT NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(10, 2) NOT NULL,
    total_amount DECIMAL(12, 2) NOT NULL,
    order_date DATE NOT NULL
);

CREATE INDEX idx_category_date ON clean_sales(category, order_date);