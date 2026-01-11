import json
import os

DATA_DIR = "data"

def table_path(name):
    return os.path.join(DATA_DIR, f"{name}.json")

def create_table(name, meta):
    path = table_path(name)
    if os.path.exists(path):
        raise Exception("Table exists")

    table = {
        "schema": meta["schema"],
        "constraints": meta["constraints"],
        "indexes": {},
        "rows": []
    }

    with open(path, "w") as f:
        json.dump(table, f)
        json.dump(table, f)

def insert_row(table, row):
    path = table_path(table)
    with open(path) as f:
        data = json.load(f)

    data["rows"].append(row)

    with open(path, "w") as f:
        json.dump(data, f)

def load_table(name):
    path = table_path(name)
    if not os.path.exists(path):
        raise Exception("Table not found")

    with open(path) as f:
        return json.load(f)


def drop_table(name):
    path = table_path(name)
    if not os.path.exists(path):
        raise Exception("Table does not exist")

    os.remove(path)
