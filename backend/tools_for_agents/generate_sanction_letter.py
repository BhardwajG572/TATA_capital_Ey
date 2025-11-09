import os
from fpdf import FPDF
from langchain.tools import tool
from datetime import datetime

# Robust path construction
current_file_path = os.path.abspath(__file__)
backend_dir = os.path.dirname(os.path.dirname(current_file_path))
GENERATED_LETTERS_DIR = os.path.join(backend_dir, "generated_sanction_letters")

@tool
def generate_sanction_letter(
    customer_id: str, customer_name: str, customer_address: str, 
    loan_amount: str, tenure_years: int, monthly_emi: str
) -> dict:
    """
    Generates a formal PDF loan sanction letter and saves it to the server.
    INPUT: All customer and approved loan details.
    OUTPUT: A dictionary with the status and the file path of the generated PDF.
    """
    # --- FIX: Clean the inputs to make them PDF-friendly ---
    clean_loan_amount = loan_amount.replace("₹", "INR ")
    clean_monthly_emi = monthly_emi.replace("₹", "INR ")
    # ---------------------------------------------------------

    try:
        os.makedirs(GENERATED_LETTERS_DIR, exist_ok=True)
            
        pdf = FPDF()
        pdf.add_page()
        
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(0, 10, 'Loan Sanction Letter', 0, 1, 'C')
        pdf.ln(10)
        
        pdf.set_font("Arial", '', 12)
        pdf.cell(0, 10, f"Date: {datetime.now().strftime('%d-%b-%Y')}", 0, 1, 'R')
        pdf.cell(0, 10, f"Customer ID: {customer_id}", 0, 1, 'L')
        pdf.ln(5)

        pdf.cell(0, 10, "To,", 0, 1, 'L')
        pdf.cell(0, 6, customer_name, 0, 1, 'L')
        pdf.multi_cell(0, 6, customer_address, 0, 'L')
        pdf.ln(10)
        
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, "Subject: Sanction of Your Personal Loan", 0, 1, 'L')
        pdf.ln(5)
        
        pdf.set_font("Arial", '', 12)
        pdf.multi_cell(0, 6, f"Dear {customer_name},\n\nWe are pleased to inform you that your personal loan application has been approved. The details of the sanctioned loan are as follows:")
        pdf.ln(5)
        
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(95, 10, 'Description', 1, 0, 'C')
        pdf.cell(95, 10, 'Details', 1, 1, 'C')
        
        pdf.set_font("Arial", '', 12)
        pdf.cell(95, 10, 'Loan Amount Sanctioned', 1, 0, 'L')
        pdf.cell(95, 10, clean_loan_amount, 1, 1, 'L')
        
        pdf.cell(95, 10, 'Loan Tenure', 1, 0, 'L')
        pdf.cell(95, 10, f"{tenure_years} Years ({tenure_years * 12} months)", 1, 1, 'L')

        pdf.cell(95, 10, 'Interest Rate', 1, 0, 'L')
        pdf.cell(95, 10, "14.0% p.a. (Fixed)", 1, 1, 'L')
        
        pdf.cell(95, 10, 'Equated Monthly Installment (EMI)', 1, 0, 'L')
        pdf.cell(95, 10, clean_monthly_emi, 1, 1, 'L')
        pdf.ln(10)

        pdf.multi_cell(0, 6, "This is a system-generated letter and does not require a signature. The funds will be disbursed to your registered bank account within 2 working days.\n\nSincerely,\nTata Capital")
        
        file_path = os.path.join(GENERATED_LETTERS_DIR, f"{customer_id}_sanction_letter.pdf")
        pdf.output(file_path)
        
        download_url = f"/download/{customer_id}_sanction_letter.pdf"
        
        return {"status": "success", "file_path": download_url}
    except Exception as e:
        return {"error": f"Failed to generate PDF: {str(e)}"}