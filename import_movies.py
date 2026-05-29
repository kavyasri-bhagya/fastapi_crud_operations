import pandas as pd

from database import SessionLocal
from models import Movie

db = SessionLocal()

df = pd.read_csv("movies.csv", encoding="latin1")
for _, row in df.iterrows():

    movie = Movie(
        title=str(row["title"]),
        genres=str(row["genres"]),
        overview=str(row["overview"]),
        popularity=float(row["popularity"]),
        vote_average=float(row["vote_average"]),
        vote_count=int(row["vote_count"]),
        original_language=str(row["original_language"]),
        runtime=float(row["runtime"])
    )

    db.add(movie)

db.commit()

print("Movies imported successfully!")