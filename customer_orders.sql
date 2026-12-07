create database customer_orders_db
use customer_orders_db

create table customer_orders(
Order_ID varchar(15) primary key,
Customer_Id varchar(15) not null,
Customer_Name varchar(30) not null,
Email varchar(100) not null,
Order_Date date not null,
Product_Category varchar(30) not null,
Quantity int,
Unit_Price decimal(10,2),
State varchar(50),
Order_Amount decimal(12,2),
Customer_Segment varchar(20)
);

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
