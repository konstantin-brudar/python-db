import os

from dotenv import load_dotenv


load_dotenv()

PGSQL_LOGIN = os.getenv("PGSQL_LOGIN", "")
PGSQL_PASSWORD = os.getenv("PGSQL_PASSWORD", "")
PGSQL_HOST = "localhost"
PGSQL_DATABASE = "test_db"
