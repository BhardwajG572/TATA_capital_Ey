from pydantic import BaseModel, Field

class LoanDetails(BaseModel):
    """
    This is the structured format for loan amount and tenure.
    The descriptions are crucial as they act as instructions for the LLM.
    """
    loan_amount: int = Field(description="The loan amount, converted to a numeric integer. For example, '4 lakhs' becomes 400000, '30k' becomes 30000.")
    tenure_years: float = Field(description="The loan tenure, converted to a numeric value in years. For example, '2 and a half years' becomes 2.5.")