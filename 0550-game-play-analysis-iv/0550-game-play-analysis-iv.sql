-- Write your PostgreSQL query statement below
select ROUND(count(distinct a1.player_id):: numeric / (select count(distinct player_id) from activity),2) as fraction
from activity a1
where (player_id ,event_date-1) in (
select player_id , MIN(event_date) as first_login
from activity 
group by player_id);