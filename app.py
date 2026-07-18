import streamlit as st
from io import BytesIO
import pandas as pd
from src.dashboard import Dashboard
from src.query_executor import QueryExecutor

from src.logger import QueryLogger
# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(
    page_title="AI SQL Assistant",
    page_icon="🤖",
    layout="wide"
)

# -------------------------------------------------
# Title
# -------------------------------------------------
st.title("🤖 AI SQL Assistant")
st.caption("Ask questions about your SQLite database using natural language.")

st.info("""
### 💡 Try asking:

- Show all employees
- Show employees in Bangalore
- Show IT employees
- Who has the highest salary?
- Show all customers
- Show orders above 3000
""")

# -------------------------------------------------
# Session State
# -------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------------------------------
# Sidebar
# -------------------------------------------------
with st.sidebar:

    st.header("⚙️ Settings")

    st.success("🤖 AI SQL Assistant")

    st.write("**Database:** SQLite")

    model = st.selectbox(
        "🤖 Select Model",
        [
            "qwen2.5:3b",
            "llama3:latest"
        ]
    )
    # -------------------------
    # Query History
    # -------------------------
    st.markdown("---")
    st.subheader("🕒 Query History")

    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.write(f"• {msg['content']}")

    st.markdown("---")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# -------------------------------------------------
# Initialize Assistant
# -------------------------------------------------
assistant = QueryExecutor(model)

logger = QueryLogger()

dashboard = Dashboard()
metrics = dashboard.get_metrics()
#st.write(metrics)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("👨‍💼 Employees", metrics["employees"])

with col2:
    st.metric("🧑 Customers", metrics["customers"])

with col3:
    st.metric("🛒 Orders", metrics["orders"])

with col4:
    st.metric("🤖 Model", model)


# -------------------------------------------------
# Display Previous Messages
# -------------------------------------------------
for i, message in enumerate(st.session_state.messages):
   
    if message["role"] == "user":

        with st.chat_message("user"):
            st.write(message["content"])

    else:

        with st.chat_message("assistant"):

            st.subheader("Generated SQL")
            st.code(message["sql"], language="sql")

            if message.get("explanation"):
                st.subheader("SQL Explanation")
                st.info(message["explanation"])

            if message.get("error"):
                st.error(message["error"])

            elif message.get("result") is not None:

                df = message["result"]

                st.subheader("Result")
                st.dataframe(df, use_container_width=True)

                # -------------------------
                # Chart
                # -------------------------
                if hasattr(df, "empty") and not df.empty:

                    numeric_cols = df.select_dtypes(include="number").columns

                    if len(numeric_cols) > 0:

                        st.subheader("📊 Chart")

                        chart_column = st.selectbox(
                            "Select Numeric Column",
                            numeric_cols,
                            key=f"chart_{i}"
                        )

                        st.bar_chart(df[chart_column])

                # -------------------------
                # Download CSV
                # -------------------------
                csv = df.to_csv(index=False)

                st.download_button(
                    label="📥 Download CSV",
                    data=csv,
                    file_name="query_result.csv",
                    mime="text/csv",
                    key=f"csv_download_{i}"
                )
                excel_buffer = BytesIO()

                with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
                    df.to_excel(writer, index=False, sheet_name="Results")

                excel_buffer.seek(0)

                st.download_button(
                    label="📊 Download Excel",
                    data=excel_buffer,
                    file_name="query_result.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    key=f"excel_download_{i}"
                )
# -------------------------------------------------
# Chat Input
# -------------------------------------------------
question = st.chat_input("Ask a question about your database...")

if question:

    # Display user message immediately
    with st.chat_message("user"):
        st.write(question)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # Generate response
    with st.spinner("Generating SQL..."):

        response = assistant.ask(question)

        status = "Success" if response.get("error") is None else "Failed"

        logger.log(
        question=question,
        sql=response.get("sql", ""),
        status=status
        )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "sql": response.get("sql", ""),
            "explanation": response.get("explanation", ""),
            "error": response.get("error"),
            "result": response.get("result")
        }
    )

    st.rerun()