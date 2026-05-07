import pandas as pd

def transform_data(df):
    # Remove duplicates
    df = df.drop_duplicates()

    # Remove null values
    df = df.dropna()

    # Convert date column
    df["TransactionDate"] = pd.to_datetime(df["TransactionDate"], errors='coerce')

    # Create Revenue column (after discount)
    df["Revenue"] = df["Quantity"] * df["Price"] * (1 - df["Discount"])

    print("Data transformed successfully")
    return df