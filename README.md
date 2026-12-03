# Build Your Own Spotify Wrapped (Python + SQL + DuckDB)

The same 4-stage shape Spotify uses for Wrapped, on your laptop, free:
EVENTS -> ETL -> BATCH JOBS -> ONE ROW PER USER

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python make_events.py   # 1. fake year of events in Spotify's export format
python etl.py           # 2. extract -> transform (drop blanks, <30 s plays) -> load into DuckDB
python wrapped.py       # 3+4. batch SQL jobs -> one row -> my_wrapped.png
```

Use your real data: Spotify account -> Privacy settings -> request "Extended streaming history"
(can take up to 30 days). Unzip, then point `streaming_history.json` in etl.py at your
`Streaming_History_Audio_*.json` files (DuckDB reads a glob: `read_json_auto('Streaming_History_Audio_*.json')`).

Video walkthrough: https://youtu.be/y57uC9lgxrE (DataFlow on YouTube)

![my_wrapped](my_wrapped.png)
