import sqlalchemy
print(sqlalchemy.__version__ )
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, REAL
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# create an Engine class object
db_connection = 'postgresql://soha:example@localhost:5432/mydb'
engine = create_engine(db_connection)
# Check for db connection
try:
    conn = engine.connect()
    print('db connected')
except Exception as e:
    print(e)
    print('db not connected')
# sql_metadata = MetaData() 
# Define a schema using declarative base
Base = declarative_base()

class Movies(Base):
    __tablename__ = 'movies'
    # 'unique' == no value inserted if two rows have same value in this field
    id = Column(Integer, primary_key=True)
    directors = Column(String(100), unique=False, nullable=False)
    title = Column(String(100), nullable=False)
    actors = Column(String(100), unique=False, nullable=False)
    genres = Column(String(100), unique=False, nullable=False)
    plot = Column(String(100), unique=True, nullable=False)
    image_url = Column(String(100), unique=True, nullable=False)
    release_date = Column(Integer, nullable=False)
    rank = Column(Integer, nullable=False)
    rating = Column(REAL, nullable=False)
    running_time_secs = Column(REAL, nullable=False)

# Base.metadata.create_all(engine)

##      Inserting Data into a Table

Session = sessionmaker(bind=engine)
session = Session()
movie = Movies(
    id=1,
    directors= 'C.Nolan',
    title='Interstellar',
    actors='Mattew',
    genres='Sci-fi',
    plot='lbleblebleble ',
    image_url="s'enfout",
    release_date=2018,
    rank=8,
    rating=4.5,
    running_time_secs=180.4,
)
session.add(movie)
session.commit()