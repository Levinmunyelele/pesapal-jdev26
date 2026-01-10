def execute(ast):
    if ast is None:
        return None
    return f"Executing: {ast['type']}"
