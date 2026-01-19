import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.connect_docker import connect_docker
from utils.chrono import chrono

def main():
    conn, cur = connect_docker()

    table_name = "customers"
    item_table = "items"

    with conn:

        cur.execute(f"""
            ALTER TABLE {table_name} 
            ADD COLUMN IF NOT EXISTS category_id NUMERIC,
            ADD COLUMN IF NOT EXISTS category_code TEXT,
            ADD COLUMN IF NOT EXISTS brand TEXT
        """)

        chrono(cur.execute)(f"""
            DELETE FROM {item_table}
                WHERE category_id IS NULL 
                AND category_code IS NULL 
                AND brand IS NULL;
                """)

        chrono(cur.execute)(f"""
                UPDATE {table_name} c
                SET
                    category_id   = COALESCE(i.category_id, c.category_id),
                    category_code = COALESCE(i.category_code, c.category_code),
                    brand         = COALESCE(i.brand, c.brand)
                FROM {item_table} i
                WHERE c.product_id = i.product_id;
        """)

    cur.close()
    conn.close()

if __name__ == "__main__":
    main()