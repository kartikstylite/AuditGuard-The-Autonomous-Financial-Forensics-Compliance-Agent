from pydantic import BaseModel
from typing import List, Dict, Any

class Transaction(BaseModel):
    transaction_id: str = "TX_UNKNOWN"
    amount: float
    type: str
    oldbalanceOrg: float
    newbalanceOrig: float
    oldbalanceDest: float
    newbalanceDest: float

class InvestigationResponse(BaseModel):
    transaction_id: str
    fraud_score: float
    risk_level: str
    cited_laws: List[Dict[str, Any]]
    investigator_report: str
    supervisor_decision: Dict[str, Any]