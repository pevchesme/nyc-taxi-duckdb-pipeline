import duckdb

con = duckdb.connect("nyc_taxi.duckdb")
url_zones = "https://d37ci6vzurychx.cloudfront.net/misc/taxi+_zone_lookup.csv"
con.execute(f"""
            CREATE TABLE IF NOT EXISTS taxi_zones AS SELECT * FROM read_csv_auto('{url_zones}');
""")

print("=== FIRST 5 ROWS OF ZONES TABLE ===")
rows = con.execute("SELECT * FROM taxi_zones LIMIT 5").fetchall()
for row in rows:
    print(row)

con.close()