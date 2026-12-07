import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL 

df = pd.read_csv("customer_orders.csv")
original_count=len(df)

print("================= Original Records ======================")
print(df)

print("================= Total Number of Records ==================")
print("Total Records:", len(df))

duplicate_id = df[df.duplicated(subset="Order_ID")]

print("========= Duplicate Order ID Records ============")
print(duplicate_id.to_string())

email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

invalid_emails = df[
    ~df["Email"].astype(str).str.match(email_pattern, na=False)
]

print("============ Invalid Email Records ================")
print(invalid_emails.to_string())

invalid_dates = df[
    pd.to_datetime(df["Order_Date"], errors="coerce").isna()
]

print("============ Invalid Date Records ================")
print(invalid_dates.to_string())

invalid_prod_category = df[
    (df["Product_Category"].isna()) |
    (df["Product_Category"].fillna("").str.strip() == "") |
    (df["Product_Category"].fillna("").str.strip() == "-")
]

print("======== Missing Product Category Records =========")
print(invalid_prod_category.to_string())

quantity = pd.to_numeric(df["Quantity"], errors="coerce")

invalid_qty = df[
    quantity.isna() |
    (quantity < 0)
]

print("============ Negative Quantity Records ============")
print(invalid_qty.to_string())

price = pd.to_numeric(df["Unit_Price"], errors="coerce")

invalid_unit_price = df[
    price.isna() |
    (price <= 0)
]

print("============ Invalid Unit Price Records ============")
print(invalid_unit_price.to_string())

missing_state = df[
    (df["State"].isna()) |
    (df["State"].fillna("").str.strip() == "")
]

print("============ Missing State Records ============")
print(missing_state.to_string())

invalid_name = df[
    df["Customer_Name"].astype(str).str.len() > 30
]

print("============ Invalid Customer Name Records ===========")
print(invalid_name.to_string())

rejects = pd.concat([
    duplicate_id,
    invalid_emails,
    invalid_dates,
    invalid_prod_category,
    invalid_qty,
    invalid_unit_price,
    missing_state,
    invalid_name
]).drop_duplicates()
rejected_count=len(rejects)

print("=============== Rejected Records ===============")
print(rejects.to_string())

rejects.to_csv("rejects.csv", index=False)
print("rejects.csv created successfully!")


df=df.drop(index=rejects.index).reset_index(drop=True)
print(df) 

print(df.duplicated().sum())
print(df[["Quantity","Unit_Price","Order_Date"]].dtypes)

df["Quantity"]=pd.to_numeric(df["Quantity"])
df["Unit_Price"]=pd.to_numeric(df["Unit_Price"])
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

print(df[["Quantity","Unit_Price","Order_Date"]].dtypes)
print("Length of Long name:",len("ChristopherJohnsonVeryLongName"))

print("============Cleaned Records===============")
print(df)
df.to_csv("cleaned_customer_orders.csv",index=False)
print("cleaned_customer_orders.csv created successfully!")

df["Order_Amount"]=df["Quantity"]*df["Unit_Price"]

def get_customer_segment(order_amount):
    if order_amount >= 50000: 
       return "Premium" 
    elif order_amount >= 20000:
       return "Gold" 
    elif order_amount >= 5000: 
       return "Silver" 
    else:
       return "Standard"

df["Customer_Segment"]=df["Order_Amount"].apply(get_customer_segment)
print("==========================Transformed Data========================")
print(df)
loaded_count=len(df)

df.to_csv("cleaned_customer_orders.csv",index=False)
print(df.columns)
print(df.head())
url=URL.create(
   drivername="mysql+pymysql",
   username="root",
   password="#coforge#",
   host="localhost",
   database="customer_orders_db"
)
engine=create_engine(url)

existing_df=pd.read_sql("select Order_ID from customer_orders",con=engine)

orders=df[~df["Order_ID"].isin(existing_df["Order_ID"])]

if not orders.empty:
    orders.to_sql(
        name="customer_orders",
        con=engine,
        if_exists="append",
        index=False
    )


print("Original Records:",original_count)
print("Rejected Records:",rejected_count)
print("Loaded Records:",loaded_count)
print("Difference:",original_count-loaded_count)


