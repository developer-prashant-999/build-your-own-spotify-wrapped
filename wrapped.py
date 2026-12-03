# 4. ONE ROW PER USER: run every batch job, store the answers together, draw the card
import duckdb
from PIL import Image, ImageDraw, ImageFont

con = duckdb.connect("wrapped.duckdb")
jobs = open("wrapped.sql").read().split(";")[:-1]
song, artist, minutes, month = (con.execute(q).fetchone() for q in jobs)

row = {"top_song": song[0], "top_artist": artist[0],
       "minutes": int(minutes[0]), "top_month": month[0]}
print(row)

card = Image.new("RGB", (1080, 1920), "#1ED760")
d = ImageDraw.Draw(card)
big = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Black.ttf", 92)
small = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Black.ttf", 52)
d.text((80, 160), "YOUR 2026\nWRAPPED", font=big, fill="#121212")
for i, (label, value) in enumerate([("TOP SONG", row["top_song"]), ("TOP ARTIST", row["top_artist"]),
                                    ("MINUTES", f'{row["minutes"]:,}'), ("BIGGEST MONTH", row["top_month"])]):
    d.text((80, 620 + i * 300), label, font=small, fill="#121212")
    d.text((80, 690 + i * 300), value, font=big, fill="#FFFFFF")
card.save("my_wrapped.png")
print("saved my_wrapped.png")
