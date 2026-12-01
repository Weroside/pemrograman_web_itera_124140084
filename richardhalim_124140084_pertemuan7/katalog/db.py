import os

from dotenv import load_dotenv
from sqlalchemy import create_engine


def engine_database():
    load_dotenv()
    return create_engine(os.environ["DATABASE_URL"])
