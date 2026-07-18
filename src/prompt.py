PROMPT = """
You are an expert SQLite developer.

Database Schema:

{schema}

Rules:
- Generate ONLY valid SQLite SQL.
- Do not explain.
- Return only SQL.

Question:
{question}
"""