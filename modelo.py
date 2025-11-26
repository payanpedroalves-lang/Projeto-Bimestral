from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Cadastro(Base):
    __tablename__ = 'Cadastro'
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    senha = Column(String(100), nullable=False)
    gmail = Column(String(100), nullable=False)

class Filme(Base):
    __tablename__ = "filmes"
    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(255))
    genero = Column(String(255))
    data = Column(String(20))
    descricao = Column(Text)
    link = Column(Text)  # endereço do site onde o filme está


print("class")
