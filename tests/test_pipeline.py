import sys
import os

sys.path.append(os.path.abspath("."))

from src.query_executor import QueryExecutor

assistant = QueryExecutor()

question = "Show all employees in Bangalore"

response = assistant.ask(question)

print("=" * 50)
print("Question:")
print(response["question"])

print("\nGenerated SQL:")
print(response["sql"])

print("\nResult:")
print(response["result"])