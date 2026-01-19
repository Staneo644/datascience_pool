import os
import pandas as pd
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.connect_docker import connect_docker
from utils.create_table_str import create_table_str
from utils.chrono import chrono
import io


def main():
    conn, cur = connect_docker()
    table_name = "customers"

    tables = ["data_2022_oct", "data_2022_nov", "data_2022_dec", "data_2023_jan", "data_2023_feb"]

    with conn:
        cur.execute(f"""
            CREATE TABLE IF NOT EXISTS {table_name} (
            "event_time" TIMESTAMP,
            "event_type" TEXT,
            "product_id" INTEGER,
            "price" DOUBLE PRECISION,
            "user_id" BIGINT,
            "user_session" UUID NULL
        );""")

        for tbl in tables:
            chrono(cur.execute)(f"""
                INSERT INTO {table_name} SELECT * FROM {tbl};
            """)
    cur.close()
    conn.close()

if __name__ == "__main__":
    main()