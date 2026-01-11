import json
import os

DATA_DIR = "data"

def table_path(name):
    return os.path.join(DATA_DIR, f"{name}.json")

def create_table(name, schema):
    path = table_path(name)
    if os.path.exists(path):
        raise Exception("Table already exists")

    table = {
        "schema": schema,
        "rows": []
    }

    with open(path, "w") as f:
        json.dump(table, f)

def insert_row(table, row):
    path = table_path(table)
    with open(path) as f:
        data = json.load(f)

    data["rows"].append(row)

    with open(path, "w") as f:
        json.dump(data, f)

def drop_table(name):
    path = table_path(name)
    if not os.path.exists(path):
        raise Exception("Table does not exist")

    os.remove(path)
