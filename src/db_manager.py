import sqlite3
import pandas as pd


class DatabaseManager:
    def __init__(self, db_path="database/company.db"):
        self.db_path = db_path

    def execute_query(self, query):
        """
        Execute a SQL query and return the results as a DataFrame.
        """
        conn = sqlite3.connect(self.db_path)

        try:
            df = pd.read_sql_query(query, conn)
            return df
        except Exception as e:
            return str(e)
        finally:
            conn.close()