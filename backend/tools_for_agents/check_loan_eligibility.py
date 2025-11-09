from fastapi import HTTPException
from langchain.tools import tool
# We import the actual functions from the mock server file
from backend.api.mock_external_servers import get_credit_score, get_pre_approved_offer
# We still need the EMI calculator and customer data
from .negotiate_loan_terms import negotiate_loan_terms
from backend.api.dummy_customer_data import CUSTOMERS

@tool
def check_loan_eligibility(customer_id: str, loan_amount: float, tenure_years: int, salary_slip_provided: bool = False) -> dict:
    """
    Performs all underwriting checks for a loan application.
    It calls the Credit Bureau and Offer Mart logic directly, then applies business rules.
    INPUT: Customer ID, loan amount, tenure, and a flag indicating if a salary slip was provided.
    OUTPUT: A dictionary with the final decision: 'approved', 'rejected', or 'needs_document'.
    """
    try:
        # 1. Fetch Credit Score via direct function call
        score_data = get_credit_score(customer_id)
        credit_score = score_data["credit_score"]

        # Rule: Reject if credit score is below 700
        if credit_score < 700:
            return {"status": "rejected", "reason": f"Credit score of {credit_score} is below the minimum requirement of 700."}

        # 2. Fetch Pre-approved Limit via direct function call
        offer_data = get_pre_approved_offer(customer_id)
        limit = offer_data["pre_approved_limit"]

        # 3. Apply Business Rules from the problem statement
        if loan_amount <= limit:
            return {"status": "approved", "reason": "Loan amount is within the pre-approved limit."}

        if loan_amount > 2 * limit:
            return {"status": "rejected", "reason": f"Requested amount INR {loan_amount:,.0f} exceeds the maximum allowed limit of INR {2*limit:,.0f}."}

        if not salary_slip_provided:
            return {"status": "needs_document", "reason": "Loan amount exceeds the pre-approved limit. Please upload your latest salary slip to proceed."}
        
        # If salary slip IS provided, perform the final EMI check
        monthly_salary = CUSTOMERS[customer_id]["monthly_salary"]
        emi_details = negotiate_loan_terms.invoke({
            "loan_amount": loan_amount, "tenure_years": tenure_years
        })
        
        emi_str = emi_details.get("monthly_emi", "INR 0").replace("INR", "").replace(",", "").strip()
        emi_amount = float(emi_str)

        if emi_amount <= 0.5 * monthly_salary:
            return {"status": "approved", "reason": "EMI check passed. Approved after document verification."}
        else:
            return {"status": "rejected", "reason": f"Your EMI of INR {emi_amount:,.0f} would exceed 50% of your monthly salary (INR {0.5*monthly_salary:,.0f})."}

    except HTTPException as e:
        # Catch the error if the underlying function can't find the customer
        return {"error": f"Logic check failed: {e.detail}"}
    except Exception as e:
        return {"error": f"An unexpected error occurred during eligibility check: {str(e)}"}