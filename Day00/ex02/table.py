import os
import pandas as pd
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.connect_docker import connect_docker
from utils.clear_db import clear_db
from utils.create_table_str import create_table_str
import io

csv_path = "../subject/customer/data_2022_oct.csv"
table_name = "data_2022_oct"

conn, cur = connect_docker()
clear_db(conn, cur)

df = pd.read_csv(csv_path)
create_table_sql = create_table_str(df.columns, table_name)

print(create_table_sql)

cur.execute(create_table_sql)
conn.commit()

df["user_session"] = df["user_session"].where(df["user_session"].notna(), None)

buffer = io.StringIO()
df.to_csv(buffer, index=False, header=False, na_rep='\\N')
buffer.seek(0)

cur.copy_from(buffer, table_name, sep=',', null='\\N')
conn.commit()

cur.close()
conn.close()

print(f"✔ Table '{table_name}' created and {len(df)} rows inserted.")
