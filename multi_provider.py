from dotenv import load_dotenv
from litellm import completion

load_dotenv()

def ask_llm(model: str, question: str) -> dict:
    """One function, multiple models and providers"""
    response = completion(
        model=model,
        messages=[{"role": "user", "content": question}]
    )
    return {
        "model": response.model,
        "answer": response.choices[0].message.content,
        "tokens": response.usage.total_tokens
    }

question = "What is the capital of France? Reply in one word."

# Same code, different models / providers
providers = [
    "gpt-4o-mini",
    "claude-3-5-haiku-20241022",
    "ollama/mistral"
]

print("=== Same question, different models ===")
print(f"Question: {question} \n")
for model in providers:
    print(f"--- {model} ---")
    result = ask_llm(model, question)
    print(f"Answer: {result['answer']}")
    print(f"Tokens: {result['tokens']}\n")
