-- Create database
CREATE DATABASE intern_db;

-- Select database
USE intern_db;

-- Create batches table
CREATE TABLE batches (
    batch_id INT PRIMARY KEY,
    batch_name VARCHAR(50)
);

-- Create interns table
CREATE TABLE interns (
    intern_id INT PRIMARY KEY,
    name VARCHAR(50),
    batch_id INT,
    FOREIGN KEY (batch_id) REFERENCES batches(batch_id)
);
