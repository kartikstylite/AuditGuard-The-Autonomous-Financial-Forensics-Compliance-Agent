# AuditGuard: Autonomous Financial Forensics Agent

> **An Agentic AI system that doesn't just detect fraud—it investigates it, cites the law, and drafts the legal filing.**

---

## Project Overview
**AuditGuard** is a Multi-Agent AI system designed to automate the regulatory compliance workflow for financial institutions. 

While traditional ML models only provide a "probability score" (e.g., *90% Fraud*), they leave the heavy lifting of investigation to human analysts. AuditGuard bridges this gap by combining **Classical Machine Learning** with **Generative AI Agents** to fully automate the investigation life-cycle.

###  Problem Statement Addressed
* **Domain:** Finance (Regulatory Compliance & Security)
* **Primary Task:** **F4 (Transaction Fraud Detection)** - Identifying suspicious payments.
* **Secondary Task:** **F7 (SEC/Legal RAG)** - Retrieving relevant regulatory context.
* **Innovation:** Solving the "Black Box" problem by providing legally cited, explainable AI decisions.

---

##  Architecture & Innovation

Our solution utilizes a **Hybrid AI Pipeline**:

1.  **The Watchdog (ML Layer):** * A Scikit-Learn/XGBoost model trained on the **PaySim** dataset (F4) to detect transaction anomalies in real-time.
    * *Output:* Fraud Probability Score (0.0 - 1.0).

2.  **The Legislator (RAG Layer):** * A **Retrieval Augmented Generation (RAG)** system using **ChromaDB**. It retrieves specific sections of AML (Anti-Money Laundering) policy based on the transaction type.
    * *Output:* Exact legal text citations (e.g., "Section 404: Reporting Thresholds").

3.  **The Investigator (Agent 1):** * A Generative AI agent that synthesizes the ML score and RAG data to draft a formal **Suspicious Activity Report (SAR)**.

4.  **The Supervisor (Agent 2 - Guardrails):** * A secondary "Critic" agent that evaluates the Investigator's report. It checks for hallucinations (fake laws) and ensures the risk level matches the evidence before approving.

---

##  Tech Stack

* **Language:** Python 3.9+
* **Framework:** FastAPI (Backend), HTML/JS (Frontend Dashboard)
* **Machine Learning:** Scikit-Learn, XGBoost, Pandas
* **Generative AI:** LangChain, OpenAI GPT-4o
* **Vector Database:** ChromaDB
* **Tools:** Uvicorn, FPDF (Mock Data Generation)

---

##  Setup & Installation

Follow these steps to run the full system locally.

### 1. Clone & Install Dependencies
```bash
# Clone the repository
git clone <your-repo-link>
cd AuditGuard

# Install Python libraries
pip install -r requirements.txt
2. Configure EnvironmentCreate a .env file in the root directory and add your OpenAI API key:Code snippetOPENAI_API_KEY=sk-your-api-key-here
(Note: If no key is provided, the system runs in "Mock Mode" for demonstration purposes).3. Initialize Data & ModelsRun the helper scripts to generate synthetic data and train the local models:Bash# Generate mock PaySim CSV and AML Policy PDF
python data/generate_mock_data.py

# Train the Fraud Detection Model (The Watchdog)
python -m src.ml.train

# Index the Legal Documents (The Legislator)
python -m src.rag.indexer

4. Launch the SystemStart the FastAPI server:Bashpython -m src.api.main
 Usage GuideOpen the Dashboard: Navigate to http://localhost:8000 in your browser.Simulate a Transaction:Normal Case: Enter an amount like $500. The system will flag it as LOW RISK.Fraud Case: Enter a high amount (e.g., $15,000) and set type to CASH_OUT.View Results:See the Fraud Probability rise.Read the Generated SAR Report (notice the specific citations).Observe the Supervisor Decision badge (APPROVED/REJECTED).API Documentation: Developers can view the raw Swagger UI at http://localhost:8000/docs.

- Assessment Criteria ChecklistCriteriaImplementation DetailsInnovationAutonomous "Investigator -> Supervisor" Agent loop vs. standard chatbot.Technical ImplementationFunctional API, trained ML pipeline, Vector Search integration.AI UtilizationRAG for legal context + Multi-Agent orchestration.ImpactReduces compliance reporting time from hours to seconds.Guardrails (Bonus)Supervisor Agent explicitly validates citations to prevent hallucinations.

- Demo Video
[Link to YouTube Video Here]