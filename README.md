# DukaLens AI

> **"Your business records. Your business intelligence."**  
> *Pre-DevFest Pwani 2026 · Builders Challenge Submission*  
> **Challenge Track:** Retail & Commerce: Intelligent Customer and Business Experiences  
> **Theme:** Build Secure and Scale  
> **Live Deployment:** [https://dukalens-ai-495517171742.us-central1.run.app](https://dukalens-ai-495517171742.us-central1.run.app)  

---

## 1. Overview

**DukaLens AI** is a mobile-first intelligent retail management assistant designed specifically for Kenyan micro and small merchants—dukas, mama mbogas, kiosks, and informal grocery traders.

Combining intuitive financial record-keeping with an agentic AI assistant powered by **Google Agent Development Kit (ADK)** and **Gemini 2.5 Flash**, DukaLens transforms informal paper-based bookkeeping into grounded, actionable business intelligence.

---

## 2. Key Features

- **📊 Comprehensive Financial Dashboard:**
  - Real-time Today's Revenue, Cost of Goods Sold (COGS), Gross Profit, Operating Expenses, and Net Profit after recorded expenses.
  - 14-day interactive sales and profit trends (Plotly).
  - 7-day weekly sales target progress bar against a KES 75,000 target.
  - Top-selling products table with profit margins.
  - Recent sales transactions table.

- **🎙️ Natural Language Sales Recording (English & Kiswahili):**
  - Type or speak naturally: *"Leo nimeuza maziwa 10, kila moja shilingi 60."*
  - Structured entity extraction extracts product, quantity, and unit price.
  - **Human-in-the-Loop Confirmation:** Extracted transaction displays authoritative cost, revenue, projected gross profit, and remaining stock before user confirmation.
  - Fallback direct manual entry form for offline or direct operations.

- **📦 Proactive Inventory Management:**
  - Complete SKU catalogue tracking buying price, selling price, current stock, and reorder thresholds.
  - Transparent Restock Recommendations based on 7-day average daily sales velocity and days of inventory runway.
  - Quick stock replenishment form.

- **🤖 Grounded AI Business Adviser (Google ADK & Gemini):**
  - Conversational business agent answering in English or Kiswahili.
  - Grounded in 10 authoritative Python business tools—the model never hallucinates balances or stock.
  - **"How DukaLens Thinks" Panel:** Collapsible execution trace showing actual tools called, arguments, and returned records.

---

## 3. Technology Stack

- **Platform:** Google Antigravity
- **Agent Framework:** Google Agent Development Kit (`google-adk` 2.15.1)
- **Model:** Gemini 2.5 Flash / Gemini 2.0 Flash (`google-genai` 2.34.0)
- **Frontend:** Streamlit 1.67.0 with mobile-first custom CSS
- **Data & Charts:** Pandas, Plotly Express
- **Validation:** Pydantic 2.14.4
- **PDF Generation:** ReportLab 5.1.2
- **Testing:** Pytest 9.2.0
- **Deployment:** Google Cloud Run (Dockerfile & Procfile)

---

## 4. Quick Start (Local Run)

### 1. Set Up Environment
```bash
# Create and activate virtual environment
uv venv .venv
source .venv/bin/activate

# Install dependencies
uv pip install -r requirements.txt
```

### 2. Configure Environment Variables
Copy `.env.example` to `.env` and insert your Gemini API Key (optional for live model inference):
```bash
cp .env.example .env
```

### 3. Run Automated Tests
```bash
pytest -v tests/
```

### 4. Launch Application
```bash
streamlit run app.py
```
Open `http://localhost:8501` in your browser.

---

## 5. Submission Materials

- **Proposal Deck (PDF):** Generated in [docs/dukalens_proposal.pdf](docs/dukalens_proposal.pdf) (Source: [docs/proposal.md](docs/proposal.md))
- **3-Minute Demonstration Script:** [docs/demo-script.md](docs/demo-script.md)
- **System Architecture:** [docs/architecture.md](docs/architecture.md)
- **Deployment Guide:** [docs/deployment.md](docs/deployment.md)
- **Agent Specification:** [AGENTS.md](AGENTS.md)

---

## 6. Team & Co-Creators

- **Fredie Obiero** ([@Q4Qoph](https://github.com)) — Co-Creator
- **Joseph Kiigi Karuga** ([@apenkodersoftware](https://github.com)) — Co-Creator
