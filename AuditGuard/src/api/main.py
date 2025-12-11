from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse # <--- Added for UI
from fastapi.middleware.cors import CORSMiddleware # <--- Added for safety
import pandas as pd
import joblib
import os
from src.utils.schemas import Transaction, InvestigationResponse
from src.rag.retriever import get_retriever
from src.agents.agent_runner import AgentManager

app = FastAPI(title="AuditGuard API")

# Allow the browser to talk to the server easily
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables to hold our AI brains
model = None
retriever = None
agent_manager = None

@app.on_event("startup")
def startup_event():
    """Load the ML Model, RAG Database, and AI Agents when server starts."""
    global model, retriever, agent_manager
    
    # 1. Load ML Model
    model_path = os.path.join("src", "ml", "model.pkl")
    if os.path.exists(model_path):
        model = joblib.load(model_path)
        print("INFO: ML Model loaded successfully.")
    else:
        print("WARNING: ML Model not found. Did you run src/ml/train.py?")
    
    # 2. Load RAG System
    retriever = get_retriever()
    print("INFO: RAG Retriever initialized.")
    
    # 3. Load AI Agents
    agent_manager = AgentManager()
    print("INFO: AI Agents initialized.")

@app.get("/")
async def root():
    """Serve the Investigator Dashboard UI."""
    # This looks for index.html inside src/api/
    file_path = os.path.join("src", "api", "index.html")
    
    if os.path.exists(file_path):
        return FileResponse(file_path)
    else:
        return {"error": "UI file not found. Please create src/api/index.html"}

@app.post("/investigate_transaction", response_model=InvestigationResponse)
async def investigate_transaction(tx: Transaction):
    """The Main AI Pipeline: Watchdog -> Legislator -> Investigator -> Supervisor"""
    
    # Check if ML model is ready
    if not model:
        # Fallback if model is missing (prevents crash)
        fraud_prob = 0.5 
    else:
        # 1. ML Watchdog Layer
        # Create a dataframe matching the training input
        input_df = pd.DataFrame([{
            'amount': tx.amount,
            'oldbalanceOrg': tx.oldbalanceOrg,
            'newbalanceOrig': tx.newbalanceOrig,
            'oldbalanceDest': tx.oldbalanceDest,
            'newbalanceDest': tx.newbalanceDest,
            'type': tx.type
        }])
        
        try:
            # Get the probability (0.0 to 1.0)
            fraud_prob = float(model.predict_proba(input_df)[0][1])
        except Exception as e:
            print(f"ML Prediction Error: {e}")
            fraud_prob = 0.5

    # 2. RAG Legislator Layer
    # Search for laws relevant to this transaction type
    query = f"regulations for {tx.type} transaction amount {tx.amount}"
    
    try:
        docs = retriever.invoke(query)
        # Combine the text of found laws
        context_text = "\n\n".join([d.page_content for d in docs])
        # Format for the API response
        cited_laws = [{"source": d.metadata.get('source', 'Unknown'), "text": d.page_content[:100]+"..."} for d in docs]
    except Exception as e:
        print(f"RAG Error: {e}")
        context_text = "Regulatory context unavailable."
        cited_laws = []

    # 3. Investigator Agent Layer (Drafts the report)
    tx_dict = tx.dict()
    investigator_result = agent_manager.run_investigator(tx_dict, fraud_prob, context_text)
    
    # 4. Supervisor Agent Layer (Validates the report)
    supervisor_result = agent_manager.run_supervisor(tx_dict, investigator_result, context_text)

    # Return the final JSON to the UI
    return {
        "transaction_id": tx.transaction_id,
        "fraud_score": fraud_prob,
        "risk_level": investigator_result.get('risk_level', 'UNKNOWN'),
        "cited_laws": cited_laws,
        "investigator_report": investigator_result.get('report_text', 'Generation Failed'),
        "supervisor_decision": supervisor_result
    }

if __name__ == "__main__":
    import uvicorn
    # Run the server on localhost port 8000
    uvicorn.run(app, host="0.0.0.0", port=8000)