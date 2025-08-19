from sqlmodel import SQLModel, create_engine, Session
from typing import Generator


url_connection = 'mysql+pymysql://root:12345@127.0.0.1:3307/TaskFlow'
engine = create_engine(url_connection)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
