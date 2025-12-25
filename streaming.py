from dotenv import load_dotenv
from litellm import completion

load_dotenv()


def ask_streaming(model: str, question: str) -> dict:
    print(f"Model: {model}")
    print(f"Question: {question}")
    print(f"Answer: ", end="", flush=True)

    response = completion(
        model=model,
        messages=[{"role": "user", "content": question}],
        stream=True
    )

    full_response = ""
    for chunk in response:
        content = chunk.choices[0].delta.content
        if content:
            print(content, end="", flush=True)
            full_response += content

    print("\n")
    return full_response

print("=== Streaming Response ===")
ask_streaming("ollama/mistral", "Explain what a mortgage is in 3 sentences.")
