import sys
import os

sys.path.append(os.path.abspath("."))

from src.schema_loader import SchemaLoader

loader = SchemaLoader()

print(loader.get_schema())