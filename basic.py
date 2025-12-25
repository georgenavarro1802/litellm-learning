from dotenv import load_dotenv
from litellm import completion

load_dotenv()

# Simple call - same like OpenAI SDK
print("\n=== Simple call ===")
query = "What is a loan disclosure document? Reply in 2 sentences."
print(f"Query: {query}")
response = completion(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "user",
            "content": query
        }
    ]
)

print("\n=== Response ===")
print(response["choices"][0]["message"]["content"])

print("\n=== Metadata  ===")
print(f"Model: {response.model}")
print(f"Tokens: {response.usage.prompt_tokens}")
