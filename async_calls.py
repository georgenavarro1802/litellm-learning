import asyncio
from dotenv import load_dotenv
from litellm import acompletion

load_dotenv()

async def ask_llm_async(model: str, question: str) -> dict:
    response = await acompletion(
        model=model,
        messages=[{"role": "user", "content": question}]
    )
    return {
        "model": response.model,
        "answer": response.choices[0].message.content,
        "tokens": response.usage.total_tokens
    }

async def main():
    question = "\nWhat is 2+2? Reply with just the number"
    print(f"Question: {question}")

    # Models / Providers
    models = [
        "gpt-4o-mini",
        "claude-3-5-haiku-20241022",
        "ollama/mistral"
    ]

    print("\n=== Parallel calls to 3 providers ===")

    # Calls in parallel - no sequentials
    tasks = [ask_llm_async(model, question) for model in models]
    results = await asyncio.gather(*tasks)

    for result in results:
        print(f"Model: {result['model']}, Answer: {result['answer']} ({result['tokens']} tokens)")

asyncio.run(main())