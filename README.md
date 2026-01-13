# MiniDB – Pesapal Junior Dev Challenge 2026

## Description
MiniDB is a simple relational database engine implemented in Python with:

- CREATE / INSERT / SELECT / DROP support
- Primary & UNIQUE constraints
- SELECT with WHERE
- INNER JOIN support
- Persistent JSON storage
- Web API + simple browser frontend via Flask

## Getting Started

1. **Clone repo**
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
  
### Example SQL
```bash
CREATE TABLE users (id INT PRIMARY KEY, email TEXT UNIQUE, name TEXT);
INSERT INTO users VALUES (1, 'a@b.com', 'Levin');
INSERT INTO users VALUES (2, 'b@c.com', 'Alice');
SELECT * FROM users;
SELECT * FROM users WHERE id=1;
SELECT * FROM users JOIN orders ON users.id=orders.user_id;
DROP TABLE users;
```

## Notes
- Tables are stored in /data as JSON files
- Primary keys and unique constraints are enforced
- JOINs are supported for two-table inner joins
