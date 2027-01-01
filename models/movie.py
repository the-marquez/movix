
from sqlalchemy import Column, Integer, String

from database import Base

class Movie(Base):
    
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(100), nullable=False)
    description = Column(String(255), nullable=False)
    rating = Column(Integer, nullable=False)
    
    def __repr__(self):
        return f"<Movie(id={self.id}, title='{self.title}', description='{self.description}', rating={self.rating})>"
    

# if __name__ == "__main__":
    
#     # Ejemplo de uso de la clase Movie: python -m models.movie
#     movie = Movie(title="Inception", description="A mind-bending thriller", rating=2)
#     print(movie)