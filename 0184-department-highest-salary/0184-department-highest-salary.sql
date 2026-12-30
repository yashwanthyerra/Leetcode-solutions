-- Write your PostgreSQL query statement below
select d.name as department , e.name as employee, e.salary
from employee e
left join department d
on e.departmentId  = d.id 

where e.salary  = (select max(salary) from employee e1 where e1.departmentId = e.departmentId)

