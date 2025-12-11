import os
from fpdf import FPDF

def force_create_pdf():
    print("Attempting to generate PDF...")

    # Ensure directory exists
    if not os.path.exists("data"):
        os.makedirs("data")

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12) # Changed to standard Helvetica

    text = """
    ANTI-MONEY LAUNDERING (AML) POLICY 2025

    Section 1: Reporting Thresholds
    Any transfer exceeding $10,000 USD must be reported to the Financial Intelligence Unit within 48 hours.

    Section 2: Layering Patterns
    Transfers showing 'layering' patterns - specifically, rapid movement of funds across more than 3 accounts 
    within 24 hours - are deemed highly suspicious.

    Section 3: High-Risk Jurisdictions
    Transactions involving shell companies or accounts in high-risk jurisdictions without verifiable 
    business purpose must be frozen immediately.
    """

    pdf.multi_cell(0, 10, text)

    # specific output method
    output_path = os.path.join("data", "aml_policy.pdf")
    pdf.output(output_path)

    if os.path.exists(output_path):
        print(f"SUCCESS: PDF created at {output_path}")
    else:
        print("ERROR: PDF failed to save.")

if __name__ == "__main__":
    try:
        force_create_pdf()
    except Exception as e:
        print(f"CRITICAL ERROR: {e}")
        print("Make sure you installed requirements: pip install fpdf")
