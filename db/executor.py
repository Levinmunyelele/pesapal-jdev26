from db.storage import create_table
def execute(ast):
    if ast["type"] == "CREATE":
        # TEMP: hardcode until parser improves
        create_table("users", {
            "id": "INT",
            "name": "TEXT"
        })
        return "Table created"

    return f"Executing: {ast['type']}"
