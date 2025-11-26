from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from modelo import Base
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

print(" Conectado ao banco e tabelas criadas (se ainda não existiam)!")
