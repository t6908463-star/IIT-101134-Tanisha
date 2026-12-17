
import pandas as pd
from pandasql import sqldf

emp = pd.read_csv("emp_hdr.csv")

print("Employee data:")
print(emp)

# A. Display emps with sal between 1500 and 2000 in descending order of salary.
query_a = """
SELECT *
FROM emp
WHERE sal BETWEEN 1500 AND 2000
ORDER BY sal DESC
"""

result_a = sqldf(query_a, {"emp": emp})

print("\nA. Employees with salary between 1500 and 2000:")
print(result_a)


# B. Display all emps in sorted order of deptno in asc, job in asc, and sal in desc order.
query_b = """
SELECT *
FROM emp
ORDER BY deptno ASC, job ASC, sal DESC
"""

result_b = sqldf(query_b, {"emp": emp})

print("\nB. Employees sorted by deptno, job, and salary:")
print(result_b)


# C. Display jobwise number of employees, total salary, average salary, maximum salary, and minimum salary.

query_c = """
SELECT
    job,
    COUNT(*) AS no_of_employees,
    SUM(sal) AS total_salary,
    AVG(sal) AS average_salary,
    MAX(sal) AS maximum_salary,
    MIN(sal) AS minimum_salary
FROM emp
GROUP BY job
"""

result_c = sqldf(query_c, {"emp": emp})

print("\nC. Job-wise employee statistics:")
print(result_c)
