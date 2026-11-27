# DukaLens AI — Hackathon Proposal Deck

**Pre-DevFest Pwani 2026 · Builders Challenge**  
**Track:** Retail & Commerce: Intelligent Customer and Business Experiences  
**Theme:** Build Secure and Scale  

---

## Slide 1: DukaLens AI
- **Product Name:** DukaLens AI
- **Tagline:** Your business records. Your business intelligence.
- **Mission:** Make intelligent business management accessible to every small retailer in Kenya.
- **Track:** Retail & Commerce: Intelligent Customer and Business Experiences
- **Location & Focus:** Mombasa and Coastal Kenya (Kongowea, Nyali, Likoni, Old Town).

---

## Slide 2: The Problem
- **Informal Record-Keeping:** Millions of micro-retailers (dukas, mama mboga, kiosks) rely on paper notebooks, mental math, or loose receipts.
- **Blind Spots on Profitability:** Owners often confuse daily cash in hand with actual profit, making it difficult to know whether they are growing or losing capital.
- **Frequent Stockouts of Key Staples:** Essential fast-moving items (milk, flour, cooking oil) run out unexpectedly, leading to lost customer trust and missed revenue.
- **Software Friction:** Existing ERP and POS systems are expensive, desktop-oriented, and overly complicated for solo traders.

---

## Slide 3: The Proposed Solution
- **Mobile-First Conversational Management:** A lightweight Streamlit app that runs on any smartphone or browser.
- **Bilingual Natural Language Sales Logging:** Record sales via natural English or Kiswahili (e.g. *"Leo nimeuza maziwa 10, kila moja shilingi 60"*).
- **Strict Human-in-the-Loop Confirmation:** Extracted quantities, prices, and projected profits are reviewed and confirmed before modifying inventory.
- **Grounded AI Business Adviser:** Answers business questions in plain English or Kiswahili, backed by transparent tool execution traces.

---

## Slide 4: Technology & Workshop Architecture
- **Google Antigravity:** Agentic development platform used to plan, build, and test the solution end-to-end.
- **Google ADK (`google-adk`):** Built using `LlmAgent`, `Runner`, and `InMemorySessionService`.
- **Gemini Model:** High-speed Gemini 2.5/2.0 Flash for semantic understanding and reasoning.
- **Tool-Based RAG:** Extends the morning AI Barista RAG codelab by grounding responses in 10 deterministic Python business tools.
- **Authoritative Calculations:** Python calculates financial metrics and stock levels deterministically; LLM never invents numbers.

---

## Slide 5: Build Secure and Scale
- **Build Secure:**
  - Strict input validation and structured Pydantic schemas.
  - Mandatory human confirmation prior to inventory deduction.
  - Strict session data isolation preventing cross-tenant data leaks.
  - Zero hardcoded credentials; Application Default Credentials (ADC) and server-side secret management.
- **Build Scale:**
  - Containerized deployment on Google Cloud Run with automatic horizontal scaling.
  - Session-aware in-memory architecture for fast prototyping.
  - Future architecture designed for Google Cloud Firestore, Firebase Authentication, and multi-tenant sharding.

---

## Slide 6: Community Impact and Future Vision
- **Community Impact:**
  - Empowers informal duka owners and mama mbogas with financial clarity and inventory protection.
  - Eliminates language barriers through native Kiswahili interaction.
  - Encourages sound financial habits, assisting in loan readiness and credit scoring.
- **Future Roadmap:**
  - Multimodal handwritten notebook scanning via Gemini Vision.
  - M-Pesa statement reconciliation and payment confirmation.
  - Native Android app with offline-first synchronization using LiteRT.
