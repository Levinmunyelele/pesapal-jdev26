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
