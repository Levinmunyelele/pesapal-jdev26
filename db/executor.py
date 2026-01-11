from db.storage import create_table, insert_row, drop_table

def execute(ast):
    if ast["type"] == "CREATE":
        # TEMP: hardcode until parser improves
        create_table("users", {
            "id": "INT",
            "name": "TEXT"
        })
        return "Table created"

    if ast["type"] == "INSERT":
        # TEMP: hardcode insertion until parser improves
        insert_row("users", {"id": 1, "name": "Levin"})
        return "Row inserted"
    
    if ast["type"] == "DROP":
        drop_table(ast["table"])
        return f"Table '{ast['table']}' dropped"


    return f"Executing: {ast['type']}"
