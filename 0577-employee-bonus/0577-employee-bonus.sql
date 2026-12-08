# Write your MySQL query statement below
select name, bonus 
FROM Employee 
LEFT JOIN Bonus 
on Employee.empId = Bonus.empId 
where Bonus.bonus < 1000 or Bonus.bonus  IS NULL;