# In test_tools.py

# This script is for unit testing your specialist tools from Step 3.
# It ensures each tool works correctly before integrating it into the main AI graph.

# --- Imports ---
# Make sure to use the full path from the root of your project.
from backend.tools_for_agents.verify_customer_kyc import verify_customer_kyc
from backend.tools_for_agents.negotiate_loan_terms import negotiate_loan_terms
from backend.tools_for_agents.check_loan_eligibility import check_loan_eligibility
from backend.tools_for_agents.generate_sanction_letter import generate_sanction_letter

print("🧪 Starting Tool Tests...\n" + "="*50)

# --- Test 1: KYC Verification Tool ---
print("\n--- Testing KYC Tool ---")
# Input: A valid customer ID
print("✅ Success Case (CUST101):")
print(verify_customer_kyc.invoke({"customer_id": "CUST101"}))
# Input: An invalid customer ID
print("\n❌ Failure Case (CUST999):")
print(verify_customer_kyc.invoke({"customer_id": "CUST999"}))

# --- Test 2: Loan Negotiation (EMI) Tool ---
print("\n" + "="*50 + "\n--- Testing Loan Negotiation (EMI) Tool ---")
# Input: A standard loan request
print("✅ Standard Case (Loan: 500k, Tenure: 5 years):")
print(negotiate_loan_terms.invoke({"loan_amount": 500000, "tenure_years": 5}))

# --- Test 3: Loan Eligibility Tool (All Scenarios) ---
print("\n" + "="*50 + "\n--- Testing Loan Eligibility Tool ---")
# Scenario A: Instant Approval
print("\n✅ Scenario A: Instant Approval (CUST107 wants 400k)")
print(check_loan_eligibility.invoke({"customer_id": "CUST107", "loan_amount": 400000, "tenure_years": 4}))

# Scenario B: Needs Document
print("\n✅ Scenario B: Needs Document (CUST102 wants 400k)")
print(check_loan_eligibility.invoke({"customer_id": "CUST102", "loan_amount": 400000, "tenure_years": 5}))

# Scenario C: Approved after Document Upload
print("\n✅ Scenario C: Approved After Upload (CUST102 wants 400k)")
print(check_loan_eligibility.invoke({"customer_id": "CUST102", "loan_amount": 400000, "tenure_years": 5, "salary_slip_provided": True}))

# Scenario D: Rejected - Low Credit Score
print("\n❌ Scenario D: Rejected - Low Score (CUST104)")
print(check_loan_eligibility.invoke({"customer_id": "CUST104", "loan_amount": 100000, "tenure_years": 2}))

# Scenario E: Rejected - Amount Too High
print("\n❌ Scenario E: Rejected - Amount Too High (CUST105 wants 500k)")
print(check_loan_eligibility.invoke({"customer_id": "CUST105", "loan_amount": 500000, "tenure_years": 5}))

# Scenario F: Rejected - High EMI
print("\n❌ Scenario F: Rejected - High EMI (CUST106 wants 700k)")
print(check_loan_eligibility.invoke({"customer_id": "CUST106", "loan_amount": 700000, "tenure_years": 5, "salary_slip_provided": True}))


# --- Test 4: Sanction Letter Generation Tool ---
print("\n" + "="*50 + "\n--- Testing Sanction Letter Tool ---")
# Input: Details for a successfully approved loan
print("✅ PDF Generation Case:")
# Dummy data for the function call
letter_details = {
    "customer_id": "CUST107",
    "customer_name": "Nisha Gupta",
    "customer_address": "413 FC Road, Pune",
    "loan_amount": "₹400,000.00",
    "tenure_years": 4,
    "monthly_emi": "₹11,922.00"
}
print(generate_sanction_letter.invoke(letter_details))
print("\nCheck the 'backend/generated_sanction_letters' folder for the output PDF.")

print("\n" + "="*50 + "\n🏁 Tool Tests Complete.")