# DukaLens AI — 3-Minute Video Demonstration Script

**Event:** Pre-DevFest Pwani 2026 Builders Challenge  
**Track:** Retail & Commerce: Intelligent Customer and Business Experiences  
**Theme:** Build Secure and Scale  
**Duration:** Exactly 3 Minutes (180 seconds)  

---

### [0:00 – 0:25] The Problem & Introduction
*(Visual: Presenter on camera or title slide, transitioning to a photo or graphic of an informal Kenyan kiosk/mama mboga with handwritten paper notebooks).*

**Speaker:**
> "Jambo and welcome! Across Mombasa and Kenya, millions of micro-retailers—our mama mbogas and kiosk owners—run the heartbeat of our economy. Yet over 70% of them manage their daily livelihood using paper notebooks or mental memory.
>
> They work tirelessly from dawn to dusk, but struggle to answer the most critical questions: *Am I actually making a profit? Which items sell the fastest? And what should I restock today before my shelves sit empty?*
>
> To solve this, we built **DukaLens AI**—your business records turned into intelligent business action."

---

### [0:25 – 0:45] The Business Overview Dashboard
*(Visual: Screen recording of the DukaLens AI Streamlit dashboard at `Overview` tab. Pointing to metrics: Today's Revenue KES 1,155, Gross Profit KES 268, Weekly Target Progress bar at ~70%, and Low-Stock Alert).*

**Speaker:**
> "Here is Mwangaza Duka, our demonstration retail kiosk located at Kongowea Market in Nyali, Mombasa.
>
> Immediately upon opening DukaLens on their mobile phone, the owner sees today's performance calculated from verified transactions: today's revenue, cost of goods sold, and a clear distinction between **Gross Profit** and **Net Profit** after operating expenses.
>
> Notice our 14-day sales trend and our 7-day weekly target progress. DukaLens prominently alerts the owner that three essential products have reached low stock."

---

### [0:45 – 1:15] Grounded AI Business Adviser & Tool Transparency
*(Visual: Click to the `AI Business Adviser` tab. Click the suggestion button: 'Which products should I restock and why?'. Expand the 'How DukaLens Thinks' panel).*

**Speaker:**
> "Let's ask our AI Business Adviser: *'Which products should I restock and why?'*
>
> Watch what happens. DukaLens doesn't just guess or generate generic text. Powered by **Google ADK** and **Gemini**, it executes registered Python business tools: `get_low_stock_products` and `get_restock_recommendations`.
>
> In our transparent **'How DukaLens Thinks'** panel, judges can see the exact tool calls, parameters, and grounded records. It identifies that Rina Cooking Oil, Fresh Mandazi, and Fresh Milk need replenishment, explains that milk will run out in ~1.4 days at current sales velocity, and calculates the exact capital needed: KES 4,140."

---

### [1:15 – 1:45] Kiswahili Natural Language Sale Recording
*(Visual: Switch to `Record Sale` tab. Click or type: 'Leo nimeuza maziwa 10, kila moja shilingi 60.' Click 'Extract Sale Details').*

**Speaker:**
> "Now let's see how easy it is to record a sale in everyday Kiswahili. The merchant types or speaks:
>
> *'Leo nimeuza maziwa 10, kila moja shilingi 60.'*
>
> Gemini understands the unstructured sentence and extracts structured fields: Product name, Quantity of 10, and selling price of KES 60.
>
> But following our **Build Secure** principle, the AI does *not* write directly to the database. Instead, DukaLens matches the product against our catalogue, verifies stock availability, pulls the authoritative buying cost of KES 50, and presents a confirmation preview showing KES 600 revenue, KES 100 projected gross profit, and remaining stock of 4 packets."

---

### [1:45 – 2:05] Authorized Business Action & Instant Reactivity
*(Visual: Click the green 'Thibitisha na Rekodi Mauzo (Confirm Sale)' button. Show the celebration balloons and success banner. Switch back to `Overview` tab).*

**Speaker:**
> "The merchant reviews the details and clicks **'Confirm & Record Sale'**.
>
> Instantly, DukaLens deducts the inventory, records the sale, and generates official receipt #TX-1179.
>
> When we return to the Overview dashboard, Today's Revenue has increased from KES 1,155 to KES 1,755, Today's Gross Profit jumped to KES 368, and Milk stock is updated in real time."

---

### [2:05 – 2:30] Dynamic Grounding in Kiswahili
*(Visual: Return to `AI Business Adviser` tab. Ask: 'Nimepata faida kiasi gani leo?').*

**Speaker:**
> "Now, let's test if the AI reflects the new transaction. We ask in Kiswahili:
>
> *'Nimepata faida kiasi gani leo?'*
>
> Look at the answer: in fluent Kiswahili, the agent executes `get_profit_summary` and reports:
>
> *'Faida Ghafi (Gross Profit): KES 368.00.'*
>
> It dynamically pulled the newly confirmed sale, proving that our agent is strictly grounded in live session data rather than hallucinating static numbers."

---

### [2:30 – 3:00] Architecture, Scale & Community Impact
*(Visual: Show architecture slide or Cloud Run deployment view, concluding on the team/branding).*

**Speaker:**
> "Under the hood, DukaLens AI directly extends the morning AI Barista codelab: combining **Google Antigravity**, **Google ADK**, **Gemini 2.5 Flash**, deterministic Python business tools, and serverless deployment on **Google Cloud Run**.
>
> Our architecture guarantees strict session isolation and human-in-the-loop security today, and scales cleanly to Google Cloud Firestore and offline Android PWA tomorrow.
>
> DukaLens AI: empowering Kenyan small businesses with the intelligence they deserve. Asanteni sana!"
