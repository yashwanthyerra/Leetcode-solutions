-- Write your PostgreSQL query statement below
select distinct consecutiveNums
from (
select id,
    case 
        when id > 1 
        and
         id < (select max(id) from logs)
          and
           ((select num from logs l2 where l2.id =  l1.id+1)=(select num from logs l2 where l2.id = l1.id)) and ((select num from logs l2 where l2.id =l1.id-1)=(select num from logs l2 where l2.id=l1.id))
            then (select num from logs l2 where l2.id = l1.id ) 

        ELSE null


    end as consecutiveNums

from logs l1)
 
where consecutiveNums is NOT null;


