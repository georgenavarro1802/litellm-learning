from dotenv import load_dotenv
from litellm import completion
from pydantic import BaseModel, Field
import json

load_dotenv()

class LoadInfo(BaseModel):
    """Information extracted from a loan document"""
    borrower_name: str = Field(..., description="Full name of the borrower")
    loan_amount: float = Field(..., description="Total loan amount in dollars")
    interest_rate: float = Field(..., description="Annual interest rate in percentage")
    loan_term_years: int = Field(..., description="Loan term in years")


def extract_loan_info(document_text: str) -> LoadInfo:
    """Extract structured information from a loan document"""

    # Generate the prompt with the schema
    schema = LoadInfo.model_json_schema()

    prompt = f"""Extract loan information from this document and return as JSON

Document:
{document_text}

Return a JSON object matching this schema:
{json.dumps(schema, indent=2)}

Return ONLY valid JSON, no other text.
"""

    response = completion(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0   # Deterministic for extraction
    )

    # Parse response to Pydantic
    json_str = response.choices[0].message.content
    # Clean if response comes wit ```json
    json_str = json_str.replace("```json", "").replace("```", "").strip()

    return LoadInfo.model_validate_json(json_str)


# simulate a document
document = """
LOAN AGREEMENT 

This agreement is made between First National Bank and George Navarro (the "borrower") 
for a residential mortgage loan. 

Loan Details:
- Principal Amount: $425,000.00
- Annual Interest Rate: 6.875%
- Loan Term: 30 years
- Monthly Payment: $2,789.00

Signed on December 15, 2024
"""

print("=== Structured Extraction ===\n")
print(f"Document\n: {document}")
print("=" * 40)

loan = extract_loan_info(document)
print(f"\nExtracted (Pydantic Model):")
print(f"   Borrower: {loan.borrower_name}")
print(f"   Amount: {loan.loan_amount:,.2f}")
print(f"   Rate: {loan.interest_rate}%")
print(f"   Term: {loan.loan_term_years} years")

print(f"\nAs dict: {loan.model_dump()}")
