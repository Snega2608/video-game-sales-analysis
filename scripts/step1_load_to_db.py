import pandas as pd
import sqlite3
import os

DATA_PATH="data/vgsales.csv"
DB_PATH="database/vgsales.db"

if not os.path.exists(DATA_PATH):
    raise FileNotFoundError("CSV file not found")
    
print("Loading CSV...")
df=pd.read_csv(DATA_PATH)

print("CSV preview:")
print(df.head())

os.makedirs("database",exist_ok=True)

conn=sqlite3.connect(DB_PATH)
df.to_sql("video_games_sales",conn,if_exists="replace",index=False)
conn.close()

print("✅ database created successfully")