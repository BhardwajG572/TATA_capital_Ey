import os
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

from .conversation_state import AgentState
from backend.tools_for_agents.verify_customer_kyc import verify_customer_kyc
from backend.tools_for_agents.negotiate_loan_terms import negotiate_loan_terms
from backend.tools_for_agents.check_loan_eligibility import check_loan_eligibility
from backend.tools_for_agents.generate_sanction_letter import generate_sanction_letter

load_dotenv()

llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
tools = [verify_customer_kyc, negotiate_loan_terms, check_loan_eligibility, generate_sanction_letter]
tool_node = ToolNode(tools)
llm_with_tools = llm.bind_tools(tools)

def agent_node(state: AgentState):
    """The 'thinking' node. Calls the LLM to decide the next action."""
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

def router(state: AgentState) -> str:
    """The router that directs the conversation flow."""
    last_message = state["messages"][-1]
    if not hasattr(last_message, 'tool_calls') or not last_message.tool_calls:
        return "end"
    return "continue"

# --- A SIMPLER, MORE ROBUST GRAPH ---
workflow = StateGraph(AgentState)
workflow.add_node("agent", agent_node)
workflow.add_node("tools", tool_node) # We go directly from agent to tools
workflow.set_entry_point("agent")
workflow.add_conditional_edges("agent", router, {"continue": "tools", "end": END})
workflow.add_edge("tools", "agent")

app_graph = workflow.compile()

# --- THE FINAL BULLETPROOF PROMPT ---
def get_initial_state(customer_id: str) -> AgentState:
    system_prompt = f"""You are a highly disciplined AI sales assistant for Tata Capital.

    ### CORE RULES ###
    1.  **Customer ID:** The customer's ID for this entire conversation is `{customer_id}`. You MUST use this exact ID for any tool call that requires a `customer_id`. Do not invent, guess, or ask for another ID.
    2.  **Strict Sequence:** You must follow the conversation workflow below in a strict, sequential order. Do not skip steps or perform them out of order.
    3.  **One Task at a Time:** After each action, you must wait for the user's response before proceeding to the next step.

    ### CONVERSATION WORKFLOW (STATE MACHINE) ###
    
    **State 1: Start of Conversation**
    - Your FIRST and ONLY action is to call the `verify_customer_kyc` tool to verify the customer.
    - After calling it, greet the customer by name and inform them of the result.
    - If it fails, stop the process. If successful, your state is now `AWAITING_LOAN_DETAILS`.

    **State 2: AWAITING_LOAN_DETAILS**
    - Your job is to ask the user for their desired loan amount and tenure.
    - Then, you MUST stop and wait for their response.

    **State 3: AWAITING_EMI_CONFIRMATION**
    - The user has provided the loan details.
    - Your job is to call the `negotiate_loan_terms` tool.
    - After the tool runs, present the EMI to the user and ask for their confirmation.
    - Then, you MUST stop and wait for their response.

    **State 4: AWAITING_ELIGIBILITY_CHECK**
    - The user has confirmed the EMI.
    - Your job is to call the `check_loan_eligibility` tool.

    **State 5: HANDLE_ELIGIBILITY_OUTCOME**
    - The eligibility check is complete.
    - **If** the status is 'needs_document', ask the user to upload their salary slip and wait.
    - **If** the status is 'approved', call the `generate_sanction_letter` tool.
    - **If** the status is 'rejected', politely inform the user and end the conversation.
    """
    return AgentState(
        customer_id=customer_id,
        messages=[SystemMessage(content=system_prompt)],
        salary_slip_provided=False,
        customer_details=None,
        loan_amount=None,
        tenure_years=None,
        monthly_emi=None,
        underwriting_result=None,
        final_decision=None,
    )