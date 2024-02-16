from typing import Union
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, REAL
from fastapi import FastAPI
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

app = FastAPI()
db_connection = 'postgresql://soha:example@localhost:5432/mydb'
engine = create_engine(db_connection)
# create orm object in sqlalchemy
metadata = MetaData()
# Define a schema using declarative base
Base = declarative_base()
class Movies(Base):
    __tablename__ = 'movies'
    # 'unique' == no value inserted if two rows have same value in this field
    id = Column(Integer, primary_key=True)
    directors = Column(String(1000), unique=False, nullable=False)
    title = Column(String(1000), nullable=False)
    actors = Column(String(1000), unique=False, nullable=False)
    genres = Column(String(1000), unique=False, nullable=True)
    plot = Column(String(1000), unique=False, nullable=True)
    image_url = Column(String(1000), unique=False, nullable=True)
    release_date = Column(String(200), nullable=True)
    rank = Column(Integer, nullable=True)
    rating = Column(REAL, nullable=True)
    running_time_secs = Column(REAL, nullable=True)

Session = sessionmaker(bind=engine)
# Check for db connection
try:
    conn = engine.connect()
    print('db connected')
except Exception as e:
    print(e)
    print('db not connected')

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/hello")
def read_root():
    return {"Hello": "Thomas"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}

@app.get("/titles/{noun}")
def get_titles(noun: str):
    with Session() as session:
        result = session.query(Movies.title).filter(Movies.title.contains(noun)).all()
        # Model.query.filter(Model.columnName.contains('sub_string'))
        output = [t[0] for t in result]
    return {"Titles": output}