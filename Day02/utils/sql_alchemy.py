from sqlalchemy import URL, create_engine
from os import getenv

def get_engine():
    url_object = URL.create(
        "postgresql",
        host=getenv("POSTGRES_HOST", "localhost"),
        port=getenv("POSTGRES_PORT", "5432"),
        username=getenv("PGSQL_USERNAME"),
        password=getenv("PGSQL_PASSWORD"),
        database=getenv("PGSQL_NAME")
    )

    engine = create_engine(url_object)
    return engine
