import ollama

def chatbot(model_content, user_prompt):
    stream = ollama.chat(
        model="gemma3:12b-it-qat",
        messages=[
            {"role": "system", "content": "You are a concise coding assistant."},
            {"role": "user", "content": "Write a Python function to reverse a string."}
        ],
        stream=True,
    )