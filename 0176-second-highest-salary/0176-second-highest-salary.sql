# Write your MySQL query statement below
SELECT MAX(salary) as  SecondHighestSalary
From employee
where salary < (select MAX(salary) From employee)