import json
import time

class AgentManager:
    def __init__(self):
        print("Initializing MOCK AGENTS (No OpenAI Key needed)")

    def run_investigator(self, transaction, fraud_score, context_text):
        # Simulate AI "thinking" time
        time.sleep(1) 
        
        # Return a hardcoded "Perfect" response
        return {
            "report_text": f"MOCK REPORT: Transaction {transaction.get('transaction_id')} of amount ${transaction.get('amount')} is flagged for review. Regulatory Context cited: {context_text[:30]}...",
            "risk_level": "HIGH" if fraud_score > 0.5 else "LOW",
            "status": "DRAFT",
            "decision_confidence": 0.95
        }

    def run_supervisor(self, transaction, investigator_json, context_text):
        time.sleep(1)
        
        # Return a hardcoded "Approval"
        return {
            "status": "APPROVED",
            "confidence": 0.98,
            "reasoning": "The investigator correctly identified the mock regulation.",
            "approved_report_text": investigator_json.get("report_text")
        }