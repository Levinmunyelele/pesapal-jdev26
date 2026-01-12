import re

def parse(command: str):
    command = command.strip().rstrip(";")

    if command.upper().startswith("CREATE TABLE"):
        return parse_create(command)
    if command.upper().startswith("INSERT INTO"):
        return parse_insert(command)
    if command.upper().startswith("SELECT"):
        return parse_select(command)
    if command.upper().startswith("DROP TABLE"):
        return parse_drop(command)

    raise Exception("Unsupported SQL command")


def parse_create(cmd):
    # CREATE TABLE users (id INT PRIMARY KEY, email TEXT UNIQUE)
    m = re.match(r"CREATE TABLE (\w+) \((.+)\)", cmd, re.IGNORECASE)
    if not m:
        raise Exception("Invalid CREATE syntax")

    table = m.group(1)
    columns_raw = m.group(2).split(",")

    schema = {}
    constraints = {}

    for col in columns_raw:
        parts = col.strip().split()
        name = parts[0]
        dtype = parts[1].upper()

        schema[name] = dtype

        if "PRIMARY" in parts:
            constraints["primary"] = name
        if "UNIQUE" in parts:
            constraints.setdefault("unique", []).append(name)

    return {
        "type": "CREATE",
        "table": table,
        "schema": schema,
        "constraints": constraints
    }


def parse_insert(cmd):
    # INSERT INTO users VALUES (1, 'a@b.com', 'Levin')
    m = re.match(r"INSERT INTO (\w+) VALUES \((.+)\)", cmd, re.IGNORECASE)
    if not m:
        raise Exception("Invalid INSERT syntax")

    table = m.group(1)
    values = [v.strip().strip("'") for v in m.group(2).split(",")]

    return {
        "type": "INSERT",
        "table": table,
        "values": values
    }


def parse_select(cmd):
    # example: SELECT * FROM users JOIN orders ON users.id = orders.user_id WHERE id = 1
    where = None
    join = None

    # handle WHERE
    if "WHERE" in cmd.upper():
        cmd, where_part = cmd.split("WHERE")
        col, val = where_part.strip().split("=")
        where = (col.strip(), val.strip().strip("'"))

    parts = cmd.split()
    table = parts[3]

    # handle JOIN
    if "JOIN" in cmd.upper():
        join_idx = parts.index("JOIN")
        join_table = parts[join_idx + 1]
        on_idx = parts.index("ON")
        left_col, right_col = parts[on_idx + 1].split("=")
        join = {
            "table": join_table,
            "left_col": left_col.strip(),
            "right_col": right_col.strip()
        }

    return {
        "type": "SELECT",
        "table": table,
        "where": where,
        "join": join
    }



def parse_drop(cmd):
    # DROP TABLE users
    m = re.match(r"DROP TABLE (\w+)", cmd, re.IGNORECASE)
    if not m:
        raise Exception("Invalid DROP TABLE syntax")

    return {
        "type": "DROP",
        "table": m.group(1)
    }
