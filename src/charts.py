import streamlit as st


def show_chart(df):

    if df.empty:
        return

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) == 0:
        return

    column = st.selectbox(
        "📊 Select Column",
        numeric_cols
    )

    st.bar_chart(df[column])