from src.llm import LLM
from src.prompt import PROMPT
from src.schema_loader import SchemaLoader


class SQLGenerator:

    def __init__(self, model="qwen2.5:3b"):
        self.llm = LLM(model)
        self.schema_loader = SchemaLoader()

    def generate_sql(self, question):

        schema = self.schema_loader.get_schema()

        prompt = PROMPT.format(
            schema=schema,
            question=question
        )

        response = self.llm.generate(prompt)

        response = response.replace("```sql", "")
        response = response.replace("```", "")

        return response.strip()