
import streamlit as st
from modules.llm_engine import generate_response

st.set_page_config(page_title="AI Learning Platform")

st.title("AI Learning Platform")

lang = st.selectbox("Language", ["English", "Arabic"])
prompt = st.text_area("Enter your question")

if st.button("Ask"):
    if prompt.strip():
        st.write(generate_response(prompt, lang))
