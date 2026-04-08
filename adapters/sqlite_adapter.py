import sqlite3

class SQLiteAdapter:
    def __init__(self, db_path):
        self.db_path = db_path

    def connect(self):
        self.conn = sqlite3.connect(self.db_path)

    def get_tables(self):
        rows = self.conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        return [r[0] for r in rows]

    def get_schema(self, table_name):
        rows = self.conn.execute(f"PRAGMA table_info({table_name})").fetchall()
        return [{"name": r[1], "type": r[2], "nullable": not r[3]} for r in rows]

    def get_row_count(self, table_name):
        return self.conn.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]

    def run_query(self, query):
        return self.conn.execute(query).fetchall()
