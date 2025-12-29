import pandas as pd
import sqlite3

conn = sqlite3.connect("database/vgsales.db")
query="SELECT * From video_games_sales LIMIT 5;"
df=pd.read_sql(query,conn)
print(df)
conn.close()

