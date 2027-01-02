
from sqlalchemy import select

from database import SessionLocal
from models import Movie


def get_all_movies() -> list[Movie]:
    """Devuelve todas las películas almacenadas."""
    with SessionLocal() as session:
        stmt = select(Movie).order_by(Movie.id)
        return list(session.scalars(stmt).all())


def get_movie_by_id(movie_id: int) -> Movie | None:
    """Busca una película por su ID o devuelve None si no existe."""
    with SessionLocal() as session:
        return session.get(Movie, movie_id)


def create_movie(title: str, description: str, rating: int) -> Movie:
    """Inserta una nueva película en MySQL y devuelve el objeto creado."""
    with SessionLocal() as session:
        movie = Movie(title=title, description=description, rating=rating)
        session.add(movie)
        session.commit()
        session.refresh(movie)
        return movie

def update_movie(movie_id: int, title: str, description: str, rating: int) -> Movie | None:
    """Actualiza los datos de una película existente."""
    with SessionLocal() as session:
        movie = session.get(Movie, movie_id)
        if movie is None:
            return None
        movie.title = title
        movie.description = description
        movie.rating = rating
        session.commit()
        session.refresh(movie)
        return movie


def delete_movie(movie_id: int) -> bool:
    """Elimina una película por su ID. Devuelve True si existía."""
    with SessionLocal() as session:
        movie = session.get(Movie, movie_id)
        if movie is None:
            return False
        session.delete(movie)
        session.commit()
        return True


# if __name__ == "__main__":
#     # 1. Insertar una película de prueba (comenta esto después de la primera corrida)
#     nueva = create_movie(
#         title="The Dark Knight",
#         description="Batman enfrenta al Joker, un criminal que busca sumir a Gotham en el caos.",
#         rating=10,
#     )
#     print("Creada:", nueva)

#     # 2. Consultar todas las películas
#     peliculas = get_all_movies()
#     print("\nListado en movix_db:")
#     for pelicula in peliculas:
#         print(" -", pelicula)
