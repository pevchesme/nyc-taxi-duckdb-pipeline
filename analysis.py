import duckdb

con = duckdb.connect("nyc_taxi.duckdb")

print("=== TOP 3 PICKUP ZONES PER BOROUGH ===")
query = """
    WITH zone_counts AS (
        SELECT 
            z.Borough,
            z.Zone,
            COUNT(*) AS trip_count
        FROM yellow_trips t
        JOIN taxi_zones z ON t.PULocationID = z.LocationID
        WHERE z.Borough IS NOT NULL AND z.Borough != 'Unknown'
        GROUP BY z.Borough, z.Zone
    ),
    ranked_zones AS (
        SELECT
            Borough,
            Zone,
            trip_count,
            RANK() OVER (PARTITION BY Borough ORDER BY trip_count DESC) AS rank_in_borough
        FROM zone_counts
    )
    SELECT Borough, rank_in_borough, Zone, trip_count
    FROM ranked_zones
    WHERE rank_in_borough <= 3
    ORDER BY Borough, rank_in_borough;
"""

rows = con.execute(query).fetchall()
for borough, rank, zone, count in rows:
    print(f"{borough:15} | {rank} | {zone:30} | {count:,} trips")

con.close()