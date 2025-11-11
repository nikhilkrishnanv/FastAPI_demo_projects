from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
 
db_url = "postgresql://fastapi:fastapi@localhost:5432/demo_product"
engine = create_engine(db_url)
dbsession = sessionmaker(autocommit=False, autoflush=False, bind=engine )