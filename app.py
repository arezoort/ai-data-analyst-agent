from pathlib import Path
import pandas as pd
import streamlit as st
from analytics import analyze
from llm_router import route_question

st.title("AI Data Analyst Agent")
st.caption("Free rule-based analytics prototype. Use non-sensitive data only.")
file = st.file_uploader("Upload CSV or Excel", type=["csv", "xlsx"])
try:
    if file is None:
        df = pd.read_csv(Path(__file__).with_name("sample.csv"))
    elif file.size > 10 * 1024 * 1024:
        st.error("File must be smaller than 10 MB.")
        st.stop()
    else:
        df = pd.read_excel(file) if file.name.lower().endswith(".xlsx") else pd.read_csv(file)
    st.dataframe(df.head(20))
    st.write("Columns:", ", ".join(map(str, df.columns)))
    use_llm = st.checkbox("Use local Ollama LLM (optional)")
    question = st.text_input("Ask a question", "revenue by product")
    if st.button("Analyze"):
        command = route_question(question, df.columns) if use_llm else question
        st.caption(f"Analytics command: {command}")
        result = analyze(df, command)
        st.write(result["answer"])
        if result["table"] is not None:
            st.dataframe(result["table"])
            st.bar_chart(result["table"])
except (ValueError, OSError, ImportError) as exc:
    st.error(str(exc))
