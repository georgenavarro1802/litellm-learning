# LiteLLM Learning

Hands-on examples demonstrating LiteLLM — a unified interface for calling 100+ LLM providers with the same code.

## Why LiteLLM?

Modern AI applications need flexibility in LLM providers. Your code shouldn't change when switching between:

- **OpenAI** (GPT-4, GPT-4o-mini)
- **Anthropic** (Claude 3.5)
- **Local models** (Ollama/Mistral)
- **Azure OpenAI**
- And 100+ more

LiteLLM provides one interface for all of them.

## What's Covered

| File | Concepts |
|------|----------|
| `basic.py` | Simple completion call |
| `multi_provider.py` | Same code, different providers (OpenAI, Anthropic, Ollama) |
| `async_calls.py` | Parallel async calls with `acompletion` |
| `fallbacks.py` | Automatic fallback when a provider fails |
| `streaming.py` | Token-by-token streaming responses |
| `structured_output.py` | LLM + Pydantic for structured data extraction |

## Key Concepts Demonstrated

### 1. Multi-Provider with One Interface
```python
from litellm import completion

# Same function, any provider
response = completion(model="gpt-4o-mini", messages=[...])
response = completion(model="claude-3-5-haiku-20241022", messages=[...])
response = completion(model="ollama/mistral", messages=[...])
```

### 2. Async for Parallel Calls
```python
from litellm import acompletion

async def ask(model: str, question: str):
    response = await acompletion(model=model, messages=[...])
    return response

# Call 3 providers in parallel, not sequentially
results = await asyncio.gather(
    ask("gpt-4o-mini", question),
    ask("claude-3-5-haiku-20241022", question),
    ask("ollama/mistral", question)
)
```

### 3. Fallback Resilience
```python
models = ["gpt-4o-mini", "claude-3-5-haiku-20241022", "ollama/mistral"]

for model in models:
    try:
        return completion(model=model, messages=[...])
    except Exception:
        continue  # Try next provider
```

### 4. Structured Extraction with Pydantic
```python
class LoanInfo(BaseModel):
    borrower_name: str
    loan_amount: float
    interest_rate: float

# LLM extracts structured data, Pydantic validates
response = completion(model="gpt-4o-mini", messages=[prompt_with_schema])
loan = LoanInfo.model_validate_json(response.choices[0].message.content)
```

## Quick Start
```bash
# Clone the repo
git clone https://github.com/georgenavarro1802/litellm-learning.git
cd litellm-learning

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp env.example .env
# Edit .env with your API keys

# Run examples
python basic.py
python multi_provider.py
python async_calls.py
```

## Environment Variables

Create a `.env` file with your API keys:
```
OPENAI_API_KEY=sk-xxx
ANTHROPIC_API_KEY=sk-ant-xxx
```

For Ollama (local), make sure it's running:
```bash
ollama serve
ollama pull mistral
```

## Requirements

- Python 3.11+
- API keys for OpenAI and/or Anthropic
- Ollama installed locally (optional)

## Next Steps

This repo pairs well with:
- [fastapi-learning](https://github.com/georgenavarro1802/fastapi-learning) - Modern API development
- [langgraph-learning](https://github.com/georgenavarro1802/langgraph-learning) - Agentic workflows

## Resources

- [LiteLLM Documentation](https://docs.litellm.ai)
- [Supported Providers](https://docs.litellm.ai/docs/providers)

## License

MIT - Feel free to use, modify, and learn from this code.
