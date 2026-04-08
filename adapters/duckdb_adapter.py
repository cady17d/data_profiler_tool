import duckdb

class DuckDBAdapter:
    def __init__(self, db_path=None):
        self.db_path = db_path or ":memory:"

    def connect(self):
        self.conn = duckdb.connect(self.db_path)

    def get_tables(self):
        result = self.conn.execute(
            "SELECT table_name FROM information_schema.tables WHERE table_schema='main'"
        ).fetchall()
        return [r[0] for r in result]

    def get_schema(self, table_name):
        result = self.conn.execute(
            f"""
            SELECT column_name, data_type, is_nullable
            FROM information_schema.columns
            WHERE table_name = '{table_name}'
            """
        ).fetchall()
        return [
            {"name": r[0], "type": r[1], "nullable": r[2] == "YES"}
            for r in result
        ]

    def get_row_count(self, table_name):
        return self.conn.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]

    def run_query(self, query):
        return self.conn.execute(query).fetchall()
