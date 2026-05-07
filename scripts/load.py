from sqlalchemy import create_engine

def load_to_mysql(df):
    username = "xxx"
    password = "xxx"
    host = "localhost"
    database = "ecommerce_db"

    engine = create_engine(
        f"mysql+pymysql://{username}:{password}@{host}/{database}"
    )

    # Customers Table
    customers = df[["CustomerID"]].drop_duplicates()
    customers.to_sql("customers_dim", engine, if_exists="replace", index=False)

    # Products Table
    products = df[["ProductID", "ProductCategory"]].drop_duplicates()
    products.to_sql("products_dim", engine, if_exists="replace", index=False)

    # Fact Table
    fact = df[[
        "TransactionID", "CustomerID", "ProductID",
        "Quantity", "Price", "Discount",
        "Revenue", "TransactionDate", "PaymentMethod"
    ]]
    fact.to_sql("sales_fact", engine, if_exists="replace", index=False)

    print("Star schema loaded successfully")