import sqlite3


class Dashboard:

    def __init__(self, db_path="database/company.db"):
        self.db_path = db_path

    def get_metrics(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        metrics = {}

        tables = ["employees", "customers", "orders"]

        for table in tables:
            try:
                cursor.execute(f"SELECT COUNT(*) FROM {table}")
                metrics[table] = cursor.fetchone()[0]
            except Exception:
                metrics[table] = 0

        conn.close()
        return metrics