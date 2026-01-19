types = {"event_time": "TIMESTAMP", 
        "event_type": "TEXT", 
        "product_id": "INTEGER", 
        "price": "DOUBLE PRECISION", 
        "user_id": "BIGINT", 
        "user_session": "UUID NULL"}

items_types = {"product_id": "INTEGER",
        "category_id": "NUMERIC",
        "category_code": "TEXT",
        "brand": "TEXT",
        }

def create_table_str(df_columns, table_name, items=False):
    columns = []
    for col in df_columns:
        if items:
            col_type = items_types[col]
        else:
            col_type = types[col]
        columns.append('"' + col + '" ' + col_type)

    create_table_sql = "CREATE TABLE IF NOT EXISTS " + table_name + " (\n  " 
    for i, col in enumerate(columns):
        create_table_sql += " " + col
        if i != len(columns) - 1:
            create_table_sql += ",\n  "
    create_table_sql += "\n);"

    return create_table_sql