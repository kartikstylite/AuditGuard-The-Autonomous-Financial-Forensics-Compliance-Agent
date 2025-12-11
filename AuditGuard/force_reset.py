import os
import pandas as pd
import numpy as np
from fpdf import FPDF

def force_reset_all():
    # 1. Get the absolute path of the 'data' folder
    base_dir = os.getcwd()
    data_dir = os.path.join(base_dir, "data")
    
    print(f"Working Directory: {base_dir}")
    print(f"Target Data Directory: {data_dir}")

    # 2. Create directory if missing
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print("  -> Created 'data' directory.")
    else:
        print("  -> 'data' directory exists.")

    # ---------------------------------------------------------
    # 3. REGENERATE CSV (The Missing File)
    # ---------------------------------------------------------
    csv_path = os.path.join(data_dir, "F4_paysim.csv")
    print("\nGenerating CSV...")
    try:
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
        df.to_csv(csv_path, index=False)
        print(f"  SUCCESS: CSV saved at -> {csv_path}")
    except Exception as e:
        print(f"  ERROR generating CSV: {e}")

    # ---------------------------------------------------------
    # 4. REGENERATE PDF (Just in case)
    # ---------------------------------------------------------
    pdf_path = os.path.join(data_dir, "aml_policy.pdf")
    print("\nGenerating PDF...")
    try:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", size=12)
        content = """
        ANTI-MONEY LAUNDERING (AML) POLICY 2025
        Section 1: Reporting Thresholds
        Any transfer exceeding $10,000 USD must be reported.
        """
        pdf.multi_cell(0, 10, content)
        pdf.output(pdf_path)
        print(f"  SUCCESS: PDF saved at -> {pdf_path}")
    except Exception as e:
        print(f"  ERROR generating PDF: {e}")

if __name__ == "__main__":
    force_reset_all()
