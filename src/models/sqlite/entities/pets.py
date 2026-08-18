#Declarar as classes de entidades do banco de dados para o modelo de Pets
from sqlalchemy import Column, Integer, String
from src.models.sqlite.settings.base import Base


class PetsTable(Base):
    __tablename__ = "pets"  # Nome da tabela no banco de dados

    id = Column(Integer, primary_key=True)  # Coluna de ID como chave primária
    name = Column(String, nullable=False)  # Coluna de nome do pet, não pode ser nula
    type = Column(String, nullable=False)  # Coluna de tipo do pet, não pode ser nula

    def __repr__(self):  # Representação em string do objeto PetsTable
        return f"Pets [name={self.name}, type={self.type}]"