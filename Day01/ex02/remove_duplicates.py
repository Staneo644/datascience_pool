import glob
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.connect_docker import connect_docker
from utils.chrono import chrono


def main():
  conn, cur = connect_docker()
  table_name = "customers"
  temp_table = "temp_" + table_name

  with conn:
      
      chrono(cur.execute)(f"""
      CREATE TABLE {temp_table} AS
      SELECT 
        event_time,
        event_type,
        product_id,
        price,
        user_id,
        user_session
      FROM (
        SELECT DISTINCT ON (event_type, product_id, price, user_id, user_session, DATE_TRUNC('minute', event_time)) *
        FROM {table_name}
      ) sub;
      """)

      chrono(cur.execute)(f"""
      DROP TABLE {table_name};
      """)
      chrono(cur.execute)(f"""
      ALTER TABLE {temp_table} RENAME TO {table_name};
      """)


  cur.close()
  conn.close()

if __name__ == "__main__":
  main()