from src.sql_generator import SQLGenerator
from src.db_manager import DatabaseManager
from src.validator import SQLValidator
from src.explainer import SQLExplainer


class QueryExecutor:

    def __init__(self, model="qwen2.5:3b"):
        self.generator = SQLGenerator(model)
        self.db = DatabaseManager()
        self.validator = SQLValidator()
        self.explainer = SQLExplainer(model)

    def ask(self, question):
        # Step 1: Generate SQL
        sql = self.generator.generate_sql(question)

        # Step 2: Validate SQL
        valid, message = self.validator.validate(sql)

        if not valid:
            return {
                "question": question,
                "sql": sql,
                "explanation": "",
                "error": message,
                "result": None
            }

        # Step 3: Explain SQL
        explanation = self.explainer.explain(sql)

        # Step 4: Execute SQL
        result = self.db.execute_query(sql)

        # Step 5: Return response
        return {
            "question": question,
            "sql": sql,
            "explanation": explanation,
            "error": None,
            "result": result
        }