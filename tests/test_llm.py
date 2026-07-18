import sys
import os

sys.path.append(os.path.abspath("."))

from src.llm import LLM

llm = LLM()

response = llm.generate("Say Hello")

print(response)