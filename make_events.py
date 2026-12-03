# 1. EVENTS: a year of fake listening history, in the same format as Spotify's data export
import json, random
from datetime import datetime, timedelta

random.seed(7)
ARTISTS = {"Neon Harbor": ["Midnight Static", "Glass City", "Afterglow"],
           "The Paper Kites Club": ["Slow Rivers", "Northbound"],
           "Lumi Vega": ["Gold Hours", "Satellite Heart", "Run Wild"],
           "Echo Park Radio": ["Summer Code", "Lowlight"]}
SONGS = [(a, s) for a, songs in ARTISTS.items() for s in songs]
WEIGHTS = [9, 3, 2, 4, 1, 6, 2, 2, 3, 1]          # some songs you play way more

events, t = [], datetime(2026, 1, 1)
while t.year == 2026:
    artist, song = random.choices(SONGS, WEIGHTS)[0]
    played = random.randint(3, 240) * 1000        # how many ms you actually listened
    events.append({"ts": t.isoformat() + "Z",
                   "master_metadata_track_name": song,
                   "master_metadata_album_artist_name": artist,
                   "ms_played": played,
                   "skipped": played < 30_000})
    t += timedelta(minutes=random.randint(8, 45))

json.dump(events, open("streaming_history.json", "w"))
print(f"wrote {len(events):,} events")
