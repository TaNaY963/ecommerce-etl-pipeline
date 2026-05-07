from scripts.extract import extract_data
from scripts.transform import transform_data
from scripts.load import load_to_mysql

file_path = "data/ecommerce_sales_data.csv"

# Step 1: Extract
df = extract_data(file_path)

# Step 2: Transform
df = transform_data(df)

# Step 3: Load
load_to_mysql(df)

print("ETL Pipeline Completed Successfully")