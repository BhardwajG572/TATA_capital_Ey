# This dictionary holds all the synthetic customer data for the simulation.
# The keys are the customer IDs, which makes it easy to look up a specific customer.
# Each customer profile is designed to test a different logic path in the underwriting agent.

CUSTOMERS = {
    "CUST101": {
        "name": "Priya Sharma",
        "age": 28,
        "city": "Mumbai",
        "phone": "9876543210",
        "address": "123 Marine Drive, Mumbai",
        "credit_score": 780,
        "pre_approved_limit": 300000,
        "monthly_salary": 90000,
        "current_loan_details": {"type": "None", "outstanding": 0}
    },
    "CUST102": {
        # SCENARIO: Needs Document Upload
        # Good credit, but will request a loan amount higher than their pre-approved limit.
        "name": "Rohan Verma",
        "age": 34,
        "city": "Delhi",
        "phone": "9812345678",
        "address": "456 Connaught Place, Delhi",
        "credit_score": 760,
        "pre_approved_limit": 250000,
        "monthly_salary": 85000,
        "current_loan_details": {"type": "Car Loan", "outstanding": 150000}
    },
    "CUST103": {
        "name": "Anjali Mehta",
        "age": 45,
        "city": "Bangalore",
        "phone": "9900112233",
        "address": "789 MG Road, Bangalore",
        "credit_score": 820,
        "pre_approved_limit": 1000000,
        "monthly_salary": 200000,
        "current_loan_details": {"type": "Home Loan", "outstanding": 2500000}
    },
    "CUST104": {
        # SCENARIO: Rejection - Low Credit Score
        # This customer will be rejected immediately because their score is below 700.
        "name": "Sandeep Das",
        "age": 25,
        "city": "Kolkata",
        "phone": "9830098300",
        "address": "101 Park Street, Kolkata",
        "credit_score": 650,
        "pre_approved_limit": 100000,
        "monthly_salary": 40000,
        "current_loan_details": {"type": "None", "outstanding": 0}
    },
    "CUST105": {
        # SCENARIO: Rejection - Amount Too High
        # Good credit, but will request a loan > 2x their pre-approved limit.
        "name": "Fatima Khan",
        "age": 30,
        "city": "Hyderabad",
        "phone": "9848012345",
        "address": "210 Hitech City, Hyderabad",
        "credit_score": 790,
        "pre_approved_limit": 200000,
        "monthly_salary": 75000,
        "current_loan_details": {"type": "None", "outstanding": 0}
    },
    "CUST106": {
        # SCENARIO: Rejection - High EMI
        # Will need to upload a salary slip, but the calculated EMI will be > 50% of their salary.
        "name": "Vikram Singh",
        "age": 38,
        "city": "Chennai",
        "phone": "9840098400",
        "address": "312 T Nagar, Chennai",
        "credit_score": 720,
        "pre_approved_limit": 400000,
        "monthly_salary": 100000,
        "current_loan_details": {"type": "Personal Loan", "outstanding": 120000}
    },
    "CUST107": {
        # SCENARIO: Instant Approval
        # Excellent profile, will request a loan amount within their pre-approved limit.
        "name": "Nisha Gupta",
        "age": 29,
        "city": "Pune",
        "phone": "9890098900",
        "address": "413 FC Road, Pune",
        "credit_score": 810,
        "pre_approved_limit": 500000,
        "monthly_salary": 120000,
        "current_loan_details": {"type": "None", "outstanding": 0}
    },
    "CUST108": {
        "name": "Gaurav Bhardwaj",
        "age": 22,
        "city": "Mesra",
        "phone": "9123456789",
        "address": "BIT Mesra, Ranchi",
        "credit_score": 770,
        "pre_approved_limit": 150000,
        "monthly_salary": 60000,
        "current_loan_details": {"type": "None", "outstanding": 0}
    }
    # You can add CUST109 and CUST110 with similar normal profiles.
}