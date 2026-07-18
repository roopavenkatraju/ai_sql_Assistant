from src.llm import LLM


class SQLExplainer:

    def __init__(self, model="qwen2.5:3b"):
        self.llm = LLM(model)

    def explain(self, sql):

        prompt = f"""
You are an SQL expert.

Explain the following SQL query in simple English.

SQL:
{sql}

Keep the explanation short (2-3 sentences).
"""

        return self.llm.generate(prompt)