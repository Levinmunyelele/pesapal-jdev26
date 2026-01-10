def parse(command: str):
    tokens = command.strip().split()

    if not tokens:
        return None

    action = tokens[0].upper()

    if action == "CREATE":
        return {"type": "CREATE", "raw": command}
    if action == "INSERT":
        return {"type": "INSERT", "raw": command}
    if action == "SELECT":
        return {"type": "SELECT", "raw": command}
    if action == "UPDATE":
        return {"type": "UPDATE", "raw": command}
    if action == "DELETE":
        return {"type": "DELETE", "raw": command}

    raise Exception("Unsupported command")
