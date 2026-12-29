import duckdb

con = duckdb.connect("nyc_taxi.duckdb")

print("=== CREATING CLEAN TABLE ===")
query = """
    CREATE OR REPLACE TABLE yellow_trips_clean AS
    SELECT
        t.tpep_pickup_datetime,
        t.tpep_dropoff_datetime,
        COALESCE(t.passenger_count, 0) AS passenger_count,
        t.trip_distance,
        t.total_amount,
        z.Borough AS pickup_borough,
        z.Zone AS pickup_zone,
    FROM yellow_trips t
    LEFT JOIN taxi_zones z
        ON t.PULocationID = z.LocationID
    WHERE t.total_amount >= 0;
"""
con.execute(query)

raw_count = con.execute("SELECT COUNT(*) FROM yellow_trips").fetchone()[0]
clean_count = con.execute("SELECT COUNT(*) FROM yellow_trips_clean").fetchone()[0]
removed = raw_count - clean_count

print(f"Raw rows  : {raw_count:,}")
print(f"Clean rows: {clean_count:,}")
print(f"Removed   : {removed:,} rows (negative fares)")

con.close()