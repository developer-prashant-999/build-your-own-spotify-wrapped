# 2. ETL: Extract the raw events, Transform (clean them), Load into a table
import duckdb

con = duckdb.connect("wrapped.duckdb")
con.sql("""
    CREATE OR REPLACE TABLE plays AS
    SELECT
        CAST(ts AS TIMESTAMP)               AS played_at,
        master_metadata_track_name          AS song,
        master_metadata_album_artist_name   AS artist,
        ms_played / 60000.0                 AS minutes
    FROM read_json_auto('streaming_history.json')     -- EXTRACT
    WHERE song IS NOT NULL                             -- TRANSFORM: drop podcasts/blanks
      AND ms_played >= 30000                           -- a stream only counts after 30 s
""")                                                   # LOAD: one clean table
raw = con.execute("SELECT count(*) FROM read_json_auto('streaming_history.json')").fetchone()[0]
clean = con.execute("SELECT count(*) FROM plays").fetchone()[0]
print(f"raw events: {raw:,}  ->  clean plays: {clean:,}")
