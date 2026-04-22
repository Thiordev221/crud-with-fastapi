from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine('postgresql://postgres:Thior552005@localhost:5432/fastapi')
Session = sessionmaker(autoflush=False, bind=engine)
session = Session()