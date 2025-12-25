from dotenv import load_dotenv
from litellm import completion

load_dotenv()

# If the first model fails, use the next one
fallbacks_models = ["gpt-fake-model", "claude-3-5-haiku-20241022", "ollama/mistral"]

def ask_with_fallback(question:str) -> dict:
    errors = []

    for model in fallbacks_models:
        try:
            print(f"\nTrying model: {model}")
            response = completion(
                model=model,
                messages=[{"role": "user", "content": question}],
                timeout=10  # 10 secs max
            )
            return {
                "model": model,
                "answer": response.choices[0].message.content,
                "fallback_used": model != fallbacks_models[0]
            }
        except Exception as e:
            errors.append(f"{model}: {str(e)[:50]}")
            print(f"  Failed: {str(e)[:50]}...")
            continue

    return {"error": "All model failed", "details": errors}

# Test normal
print("=== Fallback Test ===")
question = "What is Python? One sentence."
print(f"Question: {question}")
result = ask_with_fallback(question)
print(f"Result: {result}")
