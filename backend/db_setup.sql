-- Copy and paste this into your MySQL Workbench Query Window and run it (Lightning Bolt Icon)

-- 1. Create the database if it doesn't exist
CREATE DATABASE IF NOT EXISTS mental_health_db;

-- 2. Select the database
USE mental_health_db;

-- 3. (Optional) Check if tables exist
SHOW TABLES;

-- 4. Simple test table to verify it works
CREATE TABLE IF NOT EXISTS connection_test (
    id INT AUTO_INCREMENT PRIMARY KEY,
    status VARCHAR(50)
);

INSERT INTO connection_test (status) VALUES ('Connected successfully!');

SELECT * FROM connection_test;
