# MiniDB – Pesapal Junior Dev Challenge 2026

## Description
MiniDB is a simple relational database engine implemented in Python.  
It supports SQL-like commands, persistent storage, constraints, joins, and
an interactive REPL, with a small Flask web app demonstrating CRUD usage.

This project was built as a response to the Pesapal Junior Developer Challenge 2026.

---

## Features
- CREATE / INSERT / SELECT / DROP support
- SELECT with WHERE filtering
- Primary key & UNIQUE constraints
- INNER JOIN support
- Persistent JSON-based storage
- Interactive SQL REPL
- Flask Web API and demo web interface

---

## Architecture Overview

MiniDB is organized into clearly separated layers:

- **Parser (`db/parser.py`)**  
  Parses SQL strings into an Abstract Syntax Tree (AST).

- **Executor (`db/executor.py`)**  
  Executes parsed AST operations by coordinating storage actions.

- **Storage Engine (`db/storage.py`)**  
  Handles table persistence, schema enforcement, constraints, indexing, and data access using JSON files.

- **REPL (`db/repl.py`)**  
  Provides an interactive SQL shell for direct database interaction.

- **Web Layer (`web/app.py`)**  
  Exposes MiniDB functionality via a Flask API and simple browser interface.

This separation of concerns makes the system easier to extend, test, and reason about.

---

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Levinmunyelele/pesapal-jdev26.git
cd pesapal-jdev26
```
2. **Create virtual environment & install dependencies**
  ```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
3. **Run REPL**
```bash
python3 -m db.repl
```
4. **Run Flask web app**
```bash
python3 -m web.app
```
- Visit http://127.0.0.1:5000/ to use the web interface
- Or POST queries to /query API
  
### Example SQL Usage
```bash
CREATE TABLE users (id INT PRIMARY KEY, email TEXT UNIQUE, name TEXT);
INSERT INTO users VALUES (1, 'a@b.com', 'Levin');
INSERT INTO users VALUES (2, 'b@c.com', 'Alice');
SELECT * FROM users;
SELECT * FROM users WHERE id=1;
SELECT * FROM users JOIN orders ON users.id=orders.user_id;
DROP TABLE users;
```
---
## Notes
- Tables are stored on disk in the /data directory as JSON files
- Primary and unique constraints are enforced at insert time
- JOINs currently support two-table INNER JOINs
- Index metadata is stored per table for constrained columns
  
---
## Limitations & Future Improvements
- SQL parsing is regex-based and limited in scope
- Only INNER JOINs are supported
- No UPDATE or DELETE statements
- No transactions or concurrency control
- No query optimizer
  
Planned improvements include:
- UPDATE and DELETE support
- Multi-column and secondary indexes
- LEFT / RIGHT JOINs
- Query planning and optimization
- Improved web UI

---
## Acknowledgements
This project was designed and implemented by Levin Munyelele.

AI tools (ChatGPT,Gemini) were used as development assistants for reasoning, debugging,
and documentation support. All architectural and implementation decisions were
made by the author.

