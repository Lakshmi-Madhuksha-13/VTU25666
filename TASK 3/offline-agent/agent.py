from ollama import chat
from tools import calculator

tools = [calculator]

messages = [
    {
        "role": "user",
        "content": "What is 25 multiplied by 40?"
    }
]

response = chat(
    model="llama3.2:1b",
    messages=messages,
    tools=tools
)

print("Tool call:", response.message.tool_calls)

if response.message.tool_calls:

    call = response.message.tool_calls[0]

    # Get arguments from Ollama ToolCall object
    args = call.function.arguments

    # Convert string values to numbers
    a = float(args["a"])
    b = float(args["b"])
    operation = args["operation"]

    # Execute calculator
    result = calculator(a, b, operation)

    print("Calculator result:", result)

    messages.append(response.message)

    messages.append({
        "role": "tool",
        "content": str(result)
    })

    # Ask model for final answer
    final = chat(
        model="llama3.2:1b",
        messages=messages,
        tools=tools
    )

    print("Final answer:", final.message.content)

else:
    print(response.message.content)