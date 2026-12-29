import duckdb

con = duckdb.connect("nyc_taxi.duckdb")

print("=== DATA QUALITY CHECK ===")
query = """
    SELECT
        COUNT(*) AS total_rows,
        COUNT(*) - COUNT(passenger_count) AS null_passengers,
        SUM(CASE WHEN total_amount < 0 THEN 1 ELSE 0 END) AS negative_fares,
        SUM(CASE WHEN trip_distance < 0 THEN 1 ELSE 0 END) AS zero_distance_trips
    FROM yellow_trips;
"""

result = con.execute(query).fetchone()

print(f"Total rows           : {result[0]:,}")
print(f"Null passengers_count: {result[1]:,}")
print(f"Negative total_amount: {result[2]:,}")
print(f"Zero trip_distance   : {result[3]:,}")

con.close()