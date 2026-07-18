import streamlit as st


def show_header():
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


def sidebar(messages):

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

        st.markdown("---")

        st.subheader("🕒 Query History")

        for msg in messages:
            if msg["role"] == "user":
                st.write(f"• {msg['content']}")

        st.markdown("---")

        clear = st.button("🗑 Clear Chat")

    return model, clear


def metrics(metrics, model):

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("👨‍💼 Employees", metrics["employees"])

    with col2:
        st.metric("🧑 Customers", metrics["customers"])

    with col3:
        st.metric("🛒 Orders", metrics["orders"])

    with col4:
        st.metric("🤖 Model", model)