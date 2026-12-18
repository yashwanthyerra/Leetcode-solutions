-- Write your PostgreSQL query statement below
select tweet_id 
from tweets
where length(tweets.content) > 15