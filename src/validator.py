import sqlite3


class SQLValidator:

    def __init__(self, db_path="database/company.db"):
        self.db_path = db_path

    def validate(self, sql):

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            # Only validate, don't fetch data
            cursor.execute("EXPLAIN QUERY PLAN " + sql)

            conn.close()

            return True, sql

        except Exception as e:

            conn.close()

            return False, str(e)