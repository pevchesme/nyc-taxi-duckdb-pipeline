import duckdb

con = duckdb.connect("nyc_taxi.duckdb")

url_trips = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet"
con.execute(f"""
            CREATE TABLE IF NOT EXISTS yellow_trips AS SELECT * FROM read_parquet('{url_trips}');
""")

row_count = con.execute("SELECT COUNT(*) FROM yellow_trips").fetchone()[0]
print(f"Number of rows in yellow_trips: {row_count:,}")

print("\n=== TOP 5 PICKUP ZONES ===")
top_zones = con.execute("""
    SELECT z.Zone, COUNT(*) AS trip_count
    FROM yellow_trips t
    JOIN taxi_zones z ON t.PULocationID = z.LocationID
    GROUP BY z.Zone
    ORDER BY trip_count DESC
    LIMIT 5
""").fetchall()

for zone, count in top_zones:
    print(f"{zone}: {count:,} trips")

con.close()