import sqlite3
import pandas as pd

df = pd.read_csv("jobs_clean.csv")
conn = sqlite3.connect("jobs.db")
df.to_sql("jobs", conn, if_exists="replace", index=False)
conn.close()
print("Loaded into jobs.db")