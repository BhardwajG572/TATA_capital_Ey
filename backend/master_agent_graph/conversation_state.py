from typing import TypedDict, List, Optional, Annotated
import operator

class AgentState(TypedDict):
    """
    This class defines the structure of the conversation's memory.
    Each field tracks a piece of information that the AI needs to remember.
    """
    customer_id: str
    customer_details: Optional[dict]
    loan_amount: Optional[float]
    tenure_years: Optional[int]
    monthly_emi: Optional[str]
    underwriting_result: Optional[dict]
    salary_slip_provided: bool
    final_decision: Optional[str]
    # `Annotated` and `operator.add` tells LangGraph to append messages to this list, not replace them.
    messages: Annotated[List[str], operator.add]