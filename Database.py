from sqlalchemy import *

from sqlalchemy_utils import create_database, database_exists


#note, a lot of code from https://docs.sqlalchemy.org/ detailing how to use SQL alchemy


db_url = "postgresql+psycopg://Jacob:datapass@localhost:5432/temp_workers"

if not database_exists(db_url):
    create_database(db_url)
    print("Database created.")


engine = create_engine(db_url)




