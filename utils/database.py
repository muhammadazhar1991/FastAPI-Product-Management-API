from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
db_url="postgresql://postgres:your_password@localhost: 5432/database_name"  #database url, require which database, name, username, password
engine=create_engine(db_url)          #connecting to db, require which database, name, username, password
SessionLocal=sessionmaker(autoflush=False, autocommit=False, bind=engine) #everytime connecting to server/db makes one connection