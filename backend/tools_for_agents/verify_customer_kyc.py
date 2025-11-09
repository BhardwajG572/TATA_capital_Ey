from fastapi import HTTPException
from langchain.tools import tool
from backend.api.mock_external_servers import get_customer_kyc


@tool
def verify_customer_kyc(customer_id: str) -> str:
    """
    Verifies a customer's KYC details using mock CRM data.

    This tool is designed for agent workflows to fetch customer KYC data
    without making external API calls (uses local mock logic).

    Args:
        customer_id (str): The unique identifier for the customer.

    Returns:
        str: A detailed verification summary or a descriptive error message.
    """
    print("\n[verify_customer_kyc] --- Tool Execution Started ---")

    # Step 1: Input Validation
    if not customer_id or not isinstance(customer_id, str):
        print("[Validation Error] Invalid customer_id input.")
        return "Error: Invalid input. Please provide a valid customer ID string."

    print(f"[Tool Call] Verifying KYC for customer_id: {customer_id}")

    try:
        # Step 2: Call internal mock CRM API logic
        customer_data = get_customer_kyc(customer_id)
        if not customer_data:
            raise HTTPException(status_code=404, detail="Customer record not found.")

        # Step 3: Log the found data (for debugging)
        print(f"[Tool Success] Customer found: {customer_data['name']} ({customer_id})")

        # Step 4: Construct a clean formatted response
        response = (
            f"✅ KYC Verification Successful\n"
            f"Customer ID: {customer_id}\n"
            f"Name: {customer_data.get('name', 'N/A')}\n"
            f"Phone: {customer_data.get('phone', 'N/A')}\n"
            f"City: {customer_data.get('city', 'N/A')}\n"
            f"Credit Score: {customer_data.get('credit_score', 'N/A')}\n"
            f"Pre-approved Limit: ₹{customer_data.get('pre_approved_limit', 'N/A')}\n"
        )
        return response

    except HTTPException as e:
        # Handles FastAPI-style exceptions raised by mock APIs
        print(f"[HTTP Error] {e.detail}")
        return f"❌ KYC Verification Failed: {e.detail}"

    except KeyError as e:
        print(f"[Key Error] Missing field in data: {e}")
        return f"⚠️ Incomplete data: Missing key {str(e)} in customer record."

    except Exception as e:
        # Catch-all for unexpected errors
        print(f"[Unexpected Error] {type(e).__name__}: {e}")
        return f"⚠️ An unexpected error occurred during KYC verification: {str(e)}"

    finally:
        print("[verify_customer_kyc] --- Tool Execution Completed ---\n")


