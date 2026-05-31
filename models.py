# importar as Bibliotecas
import datetime

from flask_login import UserMixin
from sqlalchemy import create_engine, String, Integer, func, Column, DateTime, ForeignKey, Float, Text, Enum
from sqlalchemy.orm import sessionmaker, declarative_base, scoped_session
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.sql.functions import current_timestamp
from werkzeug.security import generate_password_hash, check_password_hash

Base = declarative_base()
engine = create_engine('mysql+pymysql://root:senaisp@localhost:3306/banco_casa')
SessionLocalExemplo = sessionmaker(bind=engine)
Base.metadata.create_all(engine)

class Tabela_1(Base):
    __tablename__ = 'tabela_1'
    id_1 = Column(Integer, primary_key=True)
    texto = Column(Text, nullable=False)
    numero = Column(Integer, nullable=False)
    data_now = Column(DateTime,default=func.now())
    escolha = Column(Enum('mamifero','ave','reptil','anfibio','peixe','outro'), nullable=False)

    def serialize(self):
        dados = {
            "id_1": self.id_1,
            "texto": self.texto,
            "numero": self.numero,
            "data_now": self.data_now,
            "escolha": self.escolha,
        }
        return dados

class Tabela_a(Base):
    __tablename__ = 'tabela_a'
    id_a = Column(Integer, primary_key=True)
    texto1 = Column(Text, nullable=False)
    numero1 = Column(Integer, nullable=False)

    def serialize(self):
        dados = {
            "id_a": self.id_a,
            "texto1": self.texto1,
            "numero1": self.numero1,
        }
        return dados

class Tabela_1a(Base):
    __tablename__ = 'tabela_1a'
    id_1a = Column(Integer, primary_key=True)
    id1 = Column(Integer,ForeignKey('tabela_1.id_1'), nullable=False)
    ida = Column(Integer,ForeignKey('tabela_a.id_a'), nullable=False)

    def serialize(self):
        dados = {
            "id_1a": self.id_1a,
            "id_1": self.id1,
            "id_a": self.ida,
        }
        return dados