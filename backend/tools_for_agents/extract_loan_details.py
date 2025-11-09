from langchain.tools import tool
# Import the Pydantic model we just created
from backend.master_agent_graph.schemas import LoanDetails

@tool(args_schema=LoanDetails)
def extract_loan_details(loan_amount: int, tenure_years: float) -> str:
    """
    Use this tool to parse and structure the loan amount and tenure from the user's message
    into a clean, numeric format.
    """
    # The real magic happens when the LLM populates the LoanDetails schema.
    # This function's only job is to confirm that the structured data was received.
    return f"Successfully extracted loan details: Amount has been structured as {loan_amount} and Tenure as {tenure_years} years."