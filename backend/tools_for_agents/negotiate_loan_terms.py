# In backend/agents/negotiate_loan_terms.py

from langchain.tools import tool
import re

@tool
def negotiate_loan_terms(loan_amount: str, tenure_years: float, interest_rate: float = 14.0) -> dict:
    """
    Calculates the EMI (Equated Monthly Installment) for a given loan amount and tenure.
    
    Args:
        loan_amount (str): Desired loan amount (e.g., "4 lakhs", "250000", "5 L").
        tenure_years (float): Loan tenure in years.
        interest_rate (float): Annual interest rate in percent (default = 14.0).
    
    Returns:
        dict: Loan details including EMI, total payment, and error info if invalid.
    """
    print(f"\n[Tool Call] Negotiating loan terms for amount={loan_amount}, tenure={tenure_years} years, rate={interest_rate}%")

    # --- Step 1: Parse loan amount string ---
    try:
        amt = loan_amount.lower().replace(",", "").strip()
        
        if "lakh" in amt or "lac" in amt:
            numeric_part = float(re.findall(r"[\d.]+", amt)[0])
            amount = numeric_part * 100000
        elif amt.endswith("k"):
            numeric_part = float(re.findall(r"[\d.]+", amt)[0])
            amount = numeric_part * 1000
        elif amt.isdigit() or amt.replace(".", "", 1).isdigit():
            amount = float(amt)
        else:
            raise ValueError("Invalid format")
    except Exception:
        return {"error": f"❌ Invalid loan amount format: '{loan_amount}'. Please use values like '3 lakhs' or '250000'."}

    if amount <= 0 or tenure_years <= 0:
        return {"error": "❌ Loan amount and tenure must be positive numbers."}

    # --- Step 2: EMI Calculation ---
    monthly_rate = (interest_rate / 100) / 12
    months = tenure_years * 12

    emi = (
        amount * monthly_rate * (1 + monthly_rate) ** months
    ) / ((1 + monthly_rate) ** months - 1)

    total_payment = emi * months
    total_interest = total_payment - amount

    # --- Step 3: Return clean structured response ---
    result = {
        "loan_amount": f"₹{amount:,.0f}",
        "tenure_years": tenure_years,
        "interest_rate": f"{interest_rate:.2f}%",
        "monthly_emi": f"₹{emi:,.0f}",
        "total_payment": f"₹{total_payment:,.0f}",
        "total_interest": f"₹{total_interest:,.0f}",
        "summary": f"For a loan of ₹{amount:,.0f} over {tenure_years} years at {interest_rate:.1f}%, "
                   f"the EMI will be around ₹{emi:,.0f}/month."
    }

    print(f"[Tool Success] Calculated EMI: {result['monthly_emi']}")
    return result
