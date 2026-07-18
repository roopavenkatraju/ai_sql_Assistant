import sys
import os

sys.path.append(os.path.abspath("."))

from src.validator import SQLValidator

validator = SQLValidator()

sql = "SELECT * FROM employees"

valid, message = validator.validate(sql)

print(valid)
print(message)