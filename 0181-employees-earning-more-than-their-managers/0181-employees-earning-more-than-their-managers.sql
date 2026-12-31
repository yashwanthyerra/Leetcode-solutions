-- Write your PostgreSQL query statement below
select name as employee 
from employee e1
where e1.salary > coalesce((select salary from employee e2 where e2.id =  e1.managerid ),e1.salary)