-- Write your PostgreSQL query statement below
select product_id
from products 
where products.low_fats = 'Y' and products.recyclable = 'Y'
