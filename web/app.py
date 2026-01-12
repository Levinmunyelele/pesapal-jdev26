from flask import Flask, request, jsonify, render_template
from db.executor import execute
from db.parser import parse

app = Flask(__name__)

@app.route("/query", methods=["POST"])
def query():
    try:
        # Force JSON parsing, works even if Content-Type is wrong
        data = request.get_json(force=True)

        # Extract the SQL string
        sql = data.get("sql")
        if not sql:
            return jsonify({"error": "No SQL provided"}), 400

        # Debug: print received SQL (optional)
        print("Received SQL:", sql)

        # Parse SQL into AST
        ast = parse(sql)

        # Execute AST
        result = execute(ast)

        # Return result
        return jsonify({"result": result})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    # Important: restart Flask every time you change parser/executor
    app.run(debug=True)
