import streamlit as st
from ollama import chat
from tools import calculator

st.title("🤖 Offline AI Agent")

user_input = st.text_input(
    "Ask your question:",
    placeholder="What is 25 multiplied by 40?"
)

if st.button("Ask Agent"):
    if user_input:
        response = chat(
            model="llama3.2:1b",
            messages=[{"role": "user",
                       "content": user_input}],
            tools=[calculator]
        )
        st.write(response.message)
    else:
        st.warning("Please enter a question.")
