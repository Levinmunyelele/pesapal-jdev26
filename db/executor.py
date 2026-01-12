from db.storage import (
    create_table,
    insert_row,
    select_rows,
    drop_table
)

def execute(ast):
    t = ast["type"]

    if t == "CREATE":
        create_table(
            ast["table"],
            ast["schema"],
            ast["constraints"]
        )
        return f"Table '{ast['table']}' created"


    if t == "INSERT":
        insert_row(ast["table"], ast["values"])
        return "Row inserted"

    if t == "SELECT":
        rows = select_rows(ast["table"], ast["where"])

    # handle JOIN if present
    join = ast.get("join")
    if join:
        join_rows = select_rows(join["table"])
        left_col = join["left_col"].split(".")[1]  # users.id -> id
        right_col = join["right_col"].split(".")[1]  # orders.user_id -> user_id

        joined = []
        for lrow in rows:
            for rrow in join_rows:
                if lrow[left_col] == rrow[right_col]:
                    combined = {**lrow, **rrow}  # merge dicts
                    joined.append(combined)
        rows = joined

        return rows

    if t == "DROP":
        drop_table(ast["table"])
        return f"Table '{ast['table']}' dropped"

    raise Exception("Unknown operation")
def execute(ast):
    t = ast["type"]

    if t == "CREATE":
        create_table(
            ast["table"],
            {
                "schema": ast["schema"],
                "constraints": ast["constraints"],
                "indexes": {}
            }
        )
        return f"Table '{ast['table']}' created"

    if t == "INSERT":
        insert_row(ast["table"], ast["values"])
        return "Row inserted"

    if t == "SELECT":
        rows = select_rows(ast["table"], ast["where"])

        # handle JOIN if present
        join = ast.get("join")
        if join:
            join_rows = select_rows(join["table"])
            left_col = join["left_col"].split(".")[1]  # users.id -> id
            right_col = join["right_col"].split(".")[1]  # orders.user_id -> user_id

            joined = []
            for lrow in rows:
                for rrow in join_rows:
                    if lrow[left_col] == rrow[right_col]:
                        combined = {**lrow, **rrow}  # merge dicts
                        joined.append(combined)
            rows = joined

        return rows  # always return rows, even if no join

    if t == "DROP":
        drop_table(ast["table"])
        return f"Table '{ast['table']}' dropped"

    raise Exception("Unknown operation")
