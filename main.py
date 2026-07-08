from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app=FastAPI()

movies = [
    {
        "id": 1,
        "title": "3 Idiots",
        "director": "Rajkumar Hirani",
        "genre": "Comedy Drama",
        "language": "Hindi",
        "release_year": 2009
    },
    {
        "id": 2,
        "title": "Baahubali",
        "director": "S S Rajamouli",
        "genre": "Action Drama",
        "language": "Telugu",
        "release_year": 2015
    }
]

class MovieUpdate(BaseModel):
    title: str
    director: str
    genre: str
    language:str
    release_year:int

@app.get('/')
def home():
    return {
        "message":"Welcome to Movies API!!!"
    }

@app.get('/movies')
def get_movie():
    return movies

@app.get('/movies/{movie_id}')
def get_movie_by_id(movie_id:int):
    for movie in movies:
        if movie["id"]==movie_id:
            return movie
    raise HTTPException(status_code=404, detail="Movie not found")

@app.put("/movies/{movie_id}")
def update_movie(movie_id: int, updated_movie:MovieUpdate):
    for existing_movie in movies:
            if existing_movie["id"]==movie_id:
                existing_movie.update(updated_movie.model_dump())
                return {
                    "message":"Movie Updated Successfully",
                    "Movie": existing_movie
                }
    raise HTTPException(status_code=404, detail="Movie not found")