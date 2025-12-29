import pandas as pd 
import sqlite3
import matplotlib.pyplot as plt 
import seaborn as sns

sns.set(style="whitegrid")

conn=sqlite3.connect("database/vgsales.db")

query="SELECT * From video_games_sales;"
df= pd.read_sql(query,conn) 

conn.close()

print("data loaded for visualization")

print(df.head())

#visualization 1

top_games=(df.groupby("Name")["NA_Sales"].sum().sort_values(ascending=False).head(10))

plt.figure(figsize=(10,6))
sns.barplot(x=top_games.values,y=top_games.index)
plt.title("Top 10 Best-Selling Games(North America)")
plt.xlabel("NA Sales(Millions)")
plt.ylabel("Game NAme")
plt.tight_layout()
plt.show()

#visualization 2

genre_sales=(df.groupby("Genre")["Global_Sales"] .sum().sort_values(ascending=False))

plt.figure(figsize=(10,6))
sns.barplot(x=genre_sales.values,y=genre_sales.index)
plt.title("Global Sales by Genre")
plt.xlabel("Global Sales(Millions)")
plt.ylabel("Genre")
plt.tight_layout()
plt.show()

#visualization 3

yearly_sales=(df.groupby("Year_of_Release")["Global_Sales"].sum().reset_index().dropna())

plt.figure(figsize=(10,6))
sns.lineplot(data=yearly_sales,x="Year_of_Release",y="Global_Sales")
plt.title("Global Video Game Sales Over Time")
plt.xlabel("Year")
plt.ylabel("Global Sales(Millions)")
plt.tight_layout()
plt.show()

#visualization 4

regional_sales=df[["NA_Sales","EU_Sales","JP_Sales","Other_Sales"]].sum()

plt.figure(figsize=(8,8))
plt.pie(
    regional_sales,
    labels=regional_sales.index,
    autopct="%1.1f%%",
    startangle=140
)
plt.title("Video Game Sales by Region")
plt.show()

