import os
import pandas as pd
from datetime import datetime


class QueryLogger:

    def __init__(self, log_file="logs/query_logs.csv"):
        self.log_file = log_file

        if not os.path.exists(log_file):
            df = pd.DataFrame(
                columns=[
                    "Timestamp",
                    "Question",
                    "SQL",
                    "Status"
                ]
            )
            df.to_csv(log_file, index=False)

    def log(self, question, sql, status):

        df = pd.read_csv(self.log_file)

        df.loc[len(df)] = [
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            question,
            sql,
            status
        ]

        df.to_csv(self.log_file, index=False)