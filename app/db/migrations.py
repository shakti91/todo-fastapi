from app.db.database import Base, engine
from app.models import todo


def run_migrations():
    Base.metadata.create_all(bind=engine)