from fastapi import FastAPI
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Movie

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Movie Analytics Platform"}


# Get all movies
@app.get("/movies")
def get_movies():

    db: Session = SessionLocal()

    movies = db.query(Movie).all()

    return movies


# Search by title
@app.get("/movies/search/{movie_title}")
def search_movie(movie_title: str):

    db: Session = SessionLocal()

    movies = db.query(Movie).filter(
        Movie.title.ilike(f"%{movie_title}%")
    ).all()

    return movies


# Filter by genre
@app.get("/movies/genre/{genre}")
def get_by_genre(genre: str):

    db: Session = SessionLocal()

    movies = db.query(Movie).filter(
        Movie.genres.ilike(f"%{genre}%")
    ).all()

    return movies


# Top rated movies
@app.get("/movies/top-rated")
def top_rated_movies():

    db: Session = SessionLocal()

    movies = db.query(Movie).order_by(
        Movie.vote_average.desc()
    ).limit(10).all()

    return movies


# Trending movies
@app.get("/movies/trending")
def trending_movies():

    db: Session = SessionLocal()

    movies = db.query(Movie).order_by(
        Movie.popularity.desc()
    ).limit(10).all()

    return movies


#test for commit