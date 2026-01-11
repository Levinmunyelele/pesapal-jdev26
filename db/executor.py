from db.storage import create_table, insert_row,load_table, drop_table

def execute(ast):
    t = ast["type"]

    if t == "CREATE":
        create_table(ast["table"], {
            "schema": ast["schema"],
            "constraints": ast["constraints"],
            "indexes": {}
        })
        return "Table created"

    if t == "INSERT":
        insert_row(ast["table"], ast["values"])
        return "Row inserted"

    if t == "SELECT":
        table = load_table(ast["table"])
        rows = table["rows"]

        if ast["where"]:
            col, val = ast["where"]
            idx = list(table["schema"].keys()).index(col)
            rows = [r for r in rows if str(r[idx]) == val]

        return rows
    
    if t == "DROP":
        drop_table(ast["table"])
        return f"Table '{ast['table']}' dropped"
