-- Top paying locations
SELECT Location, ROUND(AVG(salary_avg),0) as avg_salary
FROM jobs GROUP BY Location ORDER BY avg_salary DESC LIMIT 10;

-- Skill demand across all postings
SELECT SUM(sql) as sql_count, SUM(python) as python_count,
       SUM(excel) as excel_count, SUM("power bi") as powerbi_count,
       SUM(tableau) as tableau_count
FROM jobs;

-- Average salary by sector
SELECT Sector, ROUND(AVG(salary_avg),0) as avg_salary, COUNT(*) as job_count
FROM jobs GROUP BY Sector ORDER BY avg_salary DESC LIMIT 10;

-- Highest rated companies hiring
SELECT "Company Name", Rating, "Job Title"
FROM jobs ORDER BY Rating DESC LIMIT 10;