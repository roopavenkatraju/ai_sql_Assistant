import sqlite3


class SchemaLoader:
    def __init__(self, db_path="database/company.db"):
        self.db_path = db_path

    def get_schema(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        schema = ""

        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type='table'
            ORDER BY name
        """)

        tables = cursor.fetchall()

        for table in tables:

            table_name = table[0]

            schema += f"\nTable: {table_name}\n"

            cursor.execute(f"PRAGMA table_info({table_name})")

            columns = cursor.fetchall()

            for column in columns:
                schema += f" - {column[1]} ({column[2]})\n"

        conn.close()

        return schema