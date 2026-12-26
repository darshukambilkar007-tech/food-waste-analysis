-- Optional MySQL starter schema for Food Waste Analysis
CREATE DATABASE IF NOT EXISTS food_waste_db;
USE food_waste_db;

CREATE TABLE IF NOT EXISTS food_waste_records (
    record_id INT PRIMARY KEY,
    waste_date DATE NOT NULL,
    city VARCHAR(100),
    food_category VARCHAR(100),
    meal_type VARCHAR(50),
    source_name VARCHAR(100),
    quantity_prepared_kg DECIMAL(10,2),
    quantity_wasted_kg DECIMAL(10,2),
    waste_reason VARCHAR(100),
    cost_per_kg_inr DECIMAL(10,2)
);

-- Import food_waste_data.csv into this table using MySQL Workbench's
-- Table Data Import Wizard. Map date -> waste_date, source -> source_name,
-- and reason -> waste_reason.
