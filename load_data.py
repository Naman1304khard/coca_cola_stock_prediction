import pandas as pd
from sqlalchemy import create_engine
import mysql.connector

# Loading CSV files
history_df = pd.read_csv("Coca_cola_stock_history.csv")
info_df = pd.read_csv("Coca_Cola_stock_info.csv")
engine = create_engine("mysql+mysqlconnector://root:Naman1304%40khard@localhost:3306/stock_db")

# Store into SQL
history_df.to_sql("Coca_cola_stock_history",engine,if_exists="replace",index=False)
info_df.to_sql("Coca_Cola_stock_info",engine,if_exists="replace", index=False)

print("Data loaded into MySQL successfully!")