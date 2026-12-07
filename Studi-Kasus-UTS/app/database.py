import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

# Password basis data hanya ada di .env, tidak pernah ditulis di kode.
# .env sudah masuk .gitignore, jadi tidak ikut ter-commit.
load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])


class Base(DeclarativeBase):
    pass


# Dependency FastAPI: satu sesi per request, ditutup setelah selesai.
def get_db():
    db = Session(engine)
    try:
        yield db
    finally:
        db.close()
