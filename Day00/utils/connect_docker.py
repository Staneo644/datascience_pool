import os
from pathlib import Path
from dotenv import load_dotenv
from psycopg2 import connect

def connect_docker():
    env_path = Path(__file__).parent.parent / "ex00" / ".env"
    load_dotenv(env_path)

    conn = connect(
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=os.getenv("POSTGRES_PORT", "5432"),
        user=os.getenv("PGSQL_USERNAME"),
        password=os.getenv("PGSQL_PASSWORD"),
        database=os.getenv("PGSQL_NAME")
    )
    cur = conn.cursor()

    return conn, cur