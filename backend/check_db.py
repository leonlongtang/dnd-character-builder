"""One-off script to list tables and row counts. Run: python check_db.py"""
import sqlite3

conn = sqlite3.connect("dnd.db")
cur = conn.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
tables = [row[0] for row in cur.fetchall()]
print("Tables:", len(tables))
print()
for t in tables:
    cur.execute(f'SELECT COUNT(*) FROM "{t}"')
    n = cur.fetchone()[0]
    print(f"  {t}: {n} rows")
conn.close()
