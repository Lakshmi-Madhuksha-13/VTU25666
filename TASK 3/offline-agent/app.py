import streamlit as st
from ollama import chat
from tools import calculator

st.set_page_config(
    page_title="Offline AI Agent",
    page_icon="🤖"
)

st.title("🤖 Offline AI Agent")

user_input = st.text_input(
    "Enter your question:",
    placeholder="Example: What is 25 multiplied by 40?"
)

if st.button("Ask Agent"):

    if user_input.strip() == "":
        st.warning("Please enter something.")

    else:

        messages = [
            {
                "role": "user",
                "content": user_input
            }
        ]

        with st.spinner("Thinking..."):

            response = chat(
                model="llama3.2:1b",
                messages=messages,
                tools=[calculator]
            )

            if response.message.tool_calls:

                call = response.message.tool_calls[0]

                args = call.function.arguments

                a = float(args["a"])
                b = float(args["b"])
                operation = args["operation"]

                result = calculator(a, b, operation)

                messages.append(response.message)

                messages.append({
                    "role": "tool",
                    "content": str(result)
                })

                final = chat(
                    model="llama3.2:1b",
                    messages=messages,
                    tools=[calculator]
                )

                st.success(final.message.content)

            else:

                st.write(response.message.content)