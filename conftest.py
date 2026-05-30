import psycopg2
import pytest
import sqlite3

from config import PGSQL_HOST, PGSQL_DATABASE, PGSQL_LOGIN, PGSQL_PASSWORD
from db.users_table import UsersTable


def pytest_addoption(parser):
    parser.addoption(
        "--dbms",
        action="store",
        default="sqlite",
        help="Выберите СУБД: sqlite или postgresql"
    )

@pytest.fixture(scope="session")
def db_connection(request):
    dbms = request.config.getoption("dbms").lower()

    if dbms == "sqlite":
        conn = sqlite3.connect(":memory:")
    elif dbms == "postgresql":
        conn = psycopg2.connect(
            host=PGSQL_HOST,
            database=PGSQL_DATABASE,
            user=PGSQL_LOGIN,
            password=PGSQL_PASSWORD
        )
    else:
        raise pytest.UsageError(
            f"--dbms должен быть 'sqlite' или 'postgresql'. Передано: {dbms}"
        )

    yield conn
    conn.close()

@pytest.fixture(scope="function")
def db_users(db_connection):
    table = UsersTable(db_connection)
    table.create_table()
    yield table
    table.drop_table()
