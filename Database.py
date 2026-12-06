from sqlalchemy import *

from sqlalchemy_utils import create_database, database_exists


#note, a lot of code from https://docs.sqlalchemy.org/ detailing how to use SQL alchemy

#file for testint connecting

db_url = "postgresql+psycopg://postgres:data@localhost:5433/postgres"

# if not database_exists(db_url):
#     create_database(db_url)
#     print("Database created.")


engine = create_engine(db_url)

engine.connect()







