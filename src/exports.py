from io import BytesIO

import pandas as pd
import streamlit as st


def download(df, key):

    csv = df.to_csv(index=False)

    st.download_button(
        "📥 Download CSV",
        csv,
        "query_result.csv",
        "text/csv",
        key=f"csv_{key}"
    )

    excel = BytesIO()

    with pd.ExcelWriter(excel, engine="openpyxl") as writer:
        df.to_excel(writer, index=False)

    excel.seek(0)

    st.download_button(
        "📊 Download Excel",
        excel,
        "query_result.xlsx",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        key=f"excel_{key}"
    )