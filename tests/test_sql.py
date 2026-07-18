import sys
import os

sys.path.append(os.path.abspath("."))

from src.sql_generator import SQLGenerator

generator = SQLGenerator()

question = "Show all employees"

sql = generator.generate_sql(question)

print("Generated SQL:")
print(sql)