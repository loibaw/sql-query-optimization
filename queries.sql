CREATE DATABASE de_optimization_db;
USE de_optimization_db;

-- Baseline Query
SELECT * FROM employees WHERE department = 'IT' AND salary > 100000;

-- Optimization
CREATE INDEX idx_dept_salary ON employees(department, salary);

-- Optimized Query
SELECT * FROM employees WHERE department = 'IT' AND salary > 100000;