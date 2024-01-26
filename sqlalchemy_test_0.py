import json
import sqlalchemy
print(sqlalchemy.__version__ )
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, REAL
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, mapper
# Load json data
with open("./movies_mongodb.json") as f:
    # lines = f.readlines()
    content = [json.loads(i) for i in f.readlines()]
    pretty_obj = json.dumps(content[1], indent=4)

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
## To create the table
Base.metadata.create_all(engine)
## Manually Inserting Data into a Table
Session = sessionmaker(bind=engine)
session = Session()
for index, m in enumerate(content):
    movie = Movies(
        id= index,
        directors= ','.join(m['fields'].get('directors', [])),
        title=m['fields']['title'],
        actors= ','.join(m['fields'].get('actors', [])),
        genres= ','.join(m['fields'].get('genres', [])),
        plot= m['fields'].get('plot', None),
        image_url= m['fields'].get('image_url', None),
        release_date=m['fields'].get('release_date',None),
        rank= m['fields'].get('rank',None),
        rating= m['fields'].get('rating', None),
        running_time_secs= m['fields'].get('running_time_secs', None),
    )

    session.add(movie)
    session.commit()