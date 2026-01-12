import json
import os

DATA_DIR = "data"

def table_path(name):
    return os.path.join(DATA_DIR, f"{name}.json")

def create_table(name, schema, constraints):
    path = table_path(name)
    if os.path.exists(path):
        raise Exception("Table exists")

    table = {
        "schema": schema,
        "constraints": constraints,
        "indexes": {},  # index dict
        "rows": []
    }

    # Automatically create PRIMARY KEY index if exists
    pk = constraints.get("primary")
    if pk:
        table["indexes"]["primary"] = {}  # will map pk_value -> row

    os.makedirs(DATA_DIR, exist_ok=True)  # ensure folder exists
    with open(path, "w") as f:
        json.dump(table, f, indent=2)



def insert_row(table, values):
    path = table_path(table)
    with open(path) as f:
        data = json.load(f)

    schema_cols = list(data["schema"].keys())
    row = dict(zip(schema_cols, values))

    # PRIMARY KEY constraint
    pk = data["constraints"].get("primary")
    if pk:
        if row[pk] in data["indexes"].get("primary", {}):
            raise Exception("Primary key violation")
        data["indexes"]["primary"][row[pk]] = row  # add to index

    # UNIQUE constraint
    for u in data["constraints"].get("unique", []):
        for r in data["rows"]:
            if r[u] == row[u]:
                raise Exception(f"Unique constraint violation on {u}")

    data["rows"].append(row)

    with open(path, "w") as f:
        json.dump(data, f)


def load_table(name):
    path = table_path(name)
    if not os.path.exists(path):
        raise Exception("Table not found")

    with open(path) as f:
        return json.load(f)
    
    
def select_rows(table, where=None):
    data = load_table(table)
    rows = data["rows"]

    if where:
        col, val = where

        # Use PRIMARY KEY index if available
        pk = data["constraints"].get("primary")
        if pk == col:
            row = data["indexes"]["primary"].get(val)
            return [row] if row else []

        # fallback linear scan
        rows = [r for r in rows if str(r.get(col)) == val]

    return rows



def drop_table(name):
    path = table_path(name)
    if not os.path.exists(path):
        raise Exception("Table does not exist")

    os.remove(path)
