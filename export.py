import duckdb

conn = duckdb.connect(r'database\\covid_data.duckdb')

df = conn.execute("SELECT * FROM covid_summary").fetchdf()

df.to_csv('data/covid_clean.csv', index= False)
conn.close()

print("Arquivo exportardo.")