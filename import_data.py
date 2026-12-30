import pandas as pd
from sqlalchemy import create_engine

engine=create_engine("mysql+mysqlconnector://root:your_password@localhost:3306/Ecommercestore")

df= pd.read_csv("Sample - Superstore.csv",encoding="latin1")

df= df.rename(columns={
    "Customer ID": "customer_id",
    "Customer Name":"customer_name",
    "City":"city",
    "Segment":"Segment",
    "Product ID":"product_id",
    "Product Name":"product_name",
    "Category":"category",
    "Sub-Category":"sub_category",
    "Order ID":"order_id",
    "Order Date":"order_date",
    "Ship Mode":"ship_mode",
    "Sales":"sales",
    "Quantity":"quantity",
    "Discount":"discount",
    "Profit":"profit"
})

df["order_date"]=pd.to_datetime(df["order_date"]).dt.strftime("%Y-%m-%d")

df[["customer_id","customer_name","city","Segment"]].drop_duplicates(subset=["customer_id"]).to_sql("customers",con=engine, if_exists="append", index=False)
print("1/4 Customers loaded.")

df[["product_id", "product_name", "category", "sub_category"]].drop_duplicates(subset=["product_id"]).to_sql("products", con=engine, if_exists="append", index=False)
print("2/4 Products loaded.")

df[["order_id", "customer_id", "order_date", "ship_mode"]].drop_duplicates(subset=["order_id"]).to_sql("orders", con=engine, if_exists="append", index=False)
print("3/4 Orders loaded.")

df[["order_id", "product_id", "sales", "quantity", "discount", "profit"]].to_sql("order_items", con=engine, if_exists="append", index=False)
print("4/4 Order items loaded successfully!")