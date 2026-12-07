create database customer_orders_db
use customer_orders_db
DROP TABLE IF EXISTS customer_orders;

select * from customer_orders;
select count(*) from customer_orders;

-- Top 5 orders by amount. 
select * from customer_orders order by Order_Amount desc limit 5;

-- Revenue by category. 
select Product_Category, sum(Order_Amount) as Revenue from customer_orders group by Product_Category;

-- Number of orders by state. 
select State,count(*) as Number_Of_Orders from customer_orders group by State;

-- Average order value by customer segment. 
select Customer_Segment,avg(Order_Amount) as Average_Order_Value from customer_orders group by customer_segment