from db.parser import parse
from db.executor import execute

def repl():
    print("Welcome to MiniDB. Type 'exit' to quit.")
    while True:
        cmd = input("minidb> ").strip()
        if cmd.lower() in ("exit", "quit"):
            break
        try:
            ast = parse(cmd)
            result = execute(ast)
            if result is not None:
                print(result)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    repl()
