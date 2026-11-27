# DukaLens AI — System Architecture

## 1. Architectural Overview

DukaLens AI adopts a decoupled, layered architecture separating presentation, AI reasoning, tool execution, financial calculation, and session-isolated data persistence.

```mermaid
flowchart TD
    subgraph Presentation ["Presentation Layer"]
        StreamlitApp["Streamlit Mobile-First UI (app.py)"]
        DashboardView["1. Business Overview"]
        SaleRecordView["2. Record Sale (NL & Fallback)"]
        InventoryView["3. Inventory Management"]
        AdviserView["4. AI Business Adviser"]
        TracePanel["5. 'How DukaLens Thinks' Panel"]
    end

    subgraph Agentic ["AI & Agentic Layer"]
        ADKAgent["Google ADK LlmAgent (Gemini 2.5/2.0 Flash)"]
        ADKRunner["Google ADK Runner & Session Manager"]
        GeminiParser["Transaction Extractor (Pydantic / Gemini)"]
    end

    subgraph ToolsEngine ["Business Tools & Deterministic Logic"]
        ToolRegistry["DukaLensTools (10 Registered Python Callables)"]
        BizEngine["Authoritative Financial Engine (business_service.py)"]
        Validator["Transaction & Stock Validator"]
    end

    subgraph DataLayer ["Data & Session Storage"]
        SeedData[("data/business.json (Seed Dataset)")]
        SessionData[("Streamlit Session State DataStore")]
    end

    StreamlitApp --> DashboardView & SaleRecordView & InventoryView & AdviserView
    SaleRecordView --> GeminiParser --> Validator --> SessionData
    AdviserView --> ADKRunner --> ADKAgent --> ToolRegistry
    ToolRegistry --> BizEngine --> SessionData
    DashboardView --> BizEngine
    InventoryView --> SessionData
    ADKRunner --> TracePanel
    SeedData -. "Seed Copy on Session Start" .-> SessionData
```

---

## 2. Layer Responsibilities

### A. Presentation Layer (`app.py`)
- Built using **Streamlit** with mobile-responsive design, touch-friendly buttons, and forest green branding (`#1E5631`).
- Implements 4 primary views:
  1. **Business Overview:** Today's revenue, COGS, gross profit, recorded expenses, net profit, weekly target progress, and 14-day interactive Plotly sales trend.
  2. **Record Sale:** Dual-mode sales entry with natural language parsing (English & Kiswahili) and manual fallback form.
  3. **Inventory:** Stock overview, color-coded status badges, and restock recommendation alerts.
  4. **AI Business Adviser:** Conversational chat interface with Suggested Prompts and the visible **"How DukaLens Thinks"** execution trace panel.

### B. Agentic Layer (`dukalens/agent.py`)
- Built with **Google Agent Development Kit (ADK)** (`google-adk`).
- Implements `google.adk.agents.LlmAgent` and `google.adk.runners.Runner` with `InMemorySessionService`.
- Model: Gemini 2.5 Flash / Gemini 2.0 Flash via `google-genai`.
- Strict instructions enforce that the model never computes financial balances directly, but instead invokes registered Python tools.

### C. Tool & Business Logic Layer (`dukalens/business_tools.py`, `dukalens/business_service.py`)
- **10 Registered Tools:**
  1. `get_business_profile()`: Store metadata, location, currency, weekly target.
  2. `get_inventory()`: Complete inventory list with prices and stock levels.
  3. `get_product_details(product_name)`: Name/alias lookup.
  4. `get_sales_summary(start_date, end_date)`: Aggregated revenue and COGS.
  5. `get_profit_summary(start_date, end_date)`: Authoritative Gross and Net profit.
  6. `get_low_stock_products()`: Products at or below threshold.
  7. `get_best_selling_products(limit)`: Top products by revenue and volume.
  8. `get_sales_trend(start_date, end_date)`: 14-day daily financial trend.
  9. `get_target_progress()`: 7-day progress against KES 75,000 target.
  10. `get_restock_recommendations()`: Run rate and reorder calculations.

### D. Data Storage Layer (`dukalens/data_store.py`)
- Seed data stored in `data/business.json` representing **Mwangaza Duka**, Mombasa.
- Each user session instantiates an independent `DataStore` deep copy in `st.session_state["store"]`.
- Mutations (e.g. sales, restocks) are confined strictly to that session, guaranteeing zero cross-tenant contamination.

---

## 3. Security Architecture (Build Secure)

1. **Human-in-the-Loop Safeguard:** Unstructured natural language inputs are extracted into preview cards for explicit user confirmation before writing to the store.
2. **Deterministic Stock Validation:** Prevents negative stock and over-selling; stock is deducted by Python logic, never by model assumption.
3. **Multi-Session Isolation:** In-memory session isolation prevents data bleeding between concurrent users.
4. **Credential Safety:** Server-side API key handling with Application Default Credentials (ADC) support; no secrets committed to version control.
