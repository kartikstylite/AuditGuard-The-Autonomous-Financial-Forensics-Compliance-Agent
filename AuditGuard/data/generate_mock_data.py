import pandas as pd
import numpy as np
from fpdf import FPDF
import os

def generate_csv():
    print("Generating mock PaySim dataset...")
    data = {
        'step': np.random.randint(1, 100, 1000),
        'type': np.random.choice(['PAYMENT', 'TRANSFER', 'CASH_OUT', 'DEBIT', 'CASH_IN'], 1000),
        'amount': np.random.exponential(1000, 1000),
        'oldbalanceOrg': np.random.uniform(0, 50000, 1000),
        'newbalanceOrig': np.random.uniform(0, 40000, 1000),
        'oldbalanceDest': np.random.uniform(0, 50000, 1000),
        'newbalanceDest': np.random.uniform(0, 50000, 1000),
        'isFraud': [0] * 950 + [1] * 50,  # 5% fraud
    }
    df = pd.DataFrame(data)
    df.to_csv('data/F4_paysim.csv', index=False)
    print("Saved data/F4_paysim.csv")

def generate_pdf():
    print("Generating mock AML Policy PDF...")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    content = """
    ANTI-MONEY LAUNDERING (AML) POLICY 2025
    
    Section 1: Reporting Thresholds
    Any transfer exceeding $10,000 USD must be reported to the Financial Intelligence Unit within 48 hours.
    
    Section 2: Layering Patterns
    Transfers showing 'layering' patterns—specifically, rapid movement of funds across more than 3 accounts 
    within 24 hours—are deemed highly suspicious.
    
    Section 3: High-Risk Jurisdictions
    Transactions involving shell companies or accounts in high-risk jurisdictions without verifiable 
    business purpose must be frozen immediately.
    """
    pdf.multi_cell(0, 10, content)
    pdf.output("data/aml_policy.pdf")
    print("Saved data/aml_policy.pdf")

if __name__ == "__main__":
    if not os.path.exists("data"):
        os.makedirs("data")
    generate_csv()
    generate_pdf()