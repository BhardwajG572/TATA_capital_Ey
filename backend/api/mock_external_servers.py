from fastapi import APIRouter, HTTPException
from .dummy_customer_data import CUSTOMERS

router = APIRouter()

# REMOVED 'async' from the function definition
@router.get("/crm/{customer_id}")
def get_customer_kyc(customer_id: str):
    """Simulates a CRM API for KYC details."""
    customer = CUSTOMERS.get(customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found in CRM")
    
    return {
        "name": customer["name"],
        "phone": customer["phone"],
        "address": customer["address"]
    }

# REMOVED 'async' from the function definition
@router.get("/credit-bureau/{customer_id}")
def get_credit_score(customer_id: str):
    """Simulates a Credit Bureau API."""
    customer = CUSTOMERS.get(customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found in Credit Bureau")
    
    return {
        "customer_id": customer_id,
        "credit_score": customer["credit_score"]
    }

# REMOVED 'async' from the function definition
@router.get("/offer-mart/{customer_id}")
def get_pre_approved_offer(customer_id: str):
    """Simulates an internal Offer Mart API."""
    customer = CUSTOMERS.get(customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found in Offer Mart")
        
    return {
        "customer_id": customer_id,
        "pre_approved_limit": customer["pre_approved_limit"]
    }
    