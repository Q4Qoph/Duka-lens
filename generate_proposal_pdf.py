"""
Generates the official 6-slide Hackathon Proposal Deck PDF for DukaLens AI.
Uses ReportLab to build a professional, styled PDF document.
"""
from pathlib import Path
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_PDF = BASE_DIR / "docs" / "dukalens_proposal.pdf"

def generate_pdf():
    OUTPUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(OUTPUT_PDF),
        pagesize=landscape(letter),
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    # Brand Colors
    c_primary = colors.HexColor("#1E5631")
    c_secondary = colors.HexColor("#2D6A4F")
    c_dark = colors.HexColor("#111827")
    c_muted = colors.HexColor("#4B5563")
    c_accent = colors.HexColor("#059669")
    c_bg_card = colors.HexColor("#F3F4F6")

    title_style = ParagraphStyle(
        "CoverTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=32,
        leading=38,
        textColor=c_primary,
        alignment=TA_LEFT
    )

    subtitle_style = ParagraphStyle(
        "CoverSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=16,
        leading=22,
        textColor=c_secondary,
        alignment=TA_LEFT
    )

    slide_heading = ParagraphStyle(
        "SlideHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=26,
        textColor=c_primary,
        spaceAfter=12
    )

    slide_subheading = ParagraphStyle(
        "SlideSubheading",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=c_secondary,
        spaceAfter=10
    )

    body_style = ParagraphStyle(
        "SlideBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=11,
        leading=16,
        textColor=c_dark
    )

    bullet_style = ParagraphStyle(
        "SlideBullet",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10.5,
        leading=15,
        textColor=c_dark,
        leftIndent=15,
        spaceAfter=6
    )

    bold_bullet_style = ParagraphStyle(
        "SlideBoldBullet",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=16,
        textColor=c_primary,
        leftIndent=15,
        spaceAfter=2
    )

    footer_style = ParagraphStyle(
        "SlideFooter",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        textColor=c_muted,
        alignment=TA_RIGHT
    )

    story = []

    # =========================================================================
    # SLIDE 1: COVER
    # =========================================================================
    story.append(Spacer(1, 40))
    story.append(Paragraph("🏪 DukaLens AI", title_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Your business records. Your business intelligence.", subtitle_style))
    story.append(Spacer(1, 15))
    story.append(HRFlowable(width="100%", thickness=3, color=c_primary, spaceAfter=25))

    cover_table_data = [
        [
            Paragraph("<b>Challenge Track:</b> Retail & Commerce — Intelligent Customer & Business Experiences", body_style),
            Paragraph("<b>Hackathon:</b> Pre-DevFest Pwani 2026 Builders Challenge", body_style)
        ],
        [
            Paragraph("<b>Theme:</b> Build Secure and Scale", body_style),
            Paragraph("<b>Location:</b> Mombasa, Coastal Kenya", body_style)
        ],
        [
            Paragraph("<b>Platform:</b> Google Antigravity, Google ADK & Gemini", body_style),
            Paragraph("<b>Deployment:</b> Google Cloud Run", body_style)
        ]
    ]
    t_cover = Table(cover_table_data, colWidths=[360, 360])
    t_cover.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_bg_card),
        ('PADDING', (0,0), (-1,-1), 12),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#E5E7EB")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E5E7EB")),
    ]))
    story.append(t_cover)
    story.append(Spacer(1, 40))
    story.append(Paragraph("Slide 1 of 6 · DukaLens AI Proposal Deck", footer_style))
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 2: THE PROBLEM
    # =========================================================================
    story.append(Paragraph("The Problem: The Informal Retail Visibility Gap", slide_heading))
    story.append(Paragraph("Micro-retailers drive over 70% of everyday retail trade in Kenya, yet operate in the dark.", slide_subheading))
    story.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceAfter=15))

    p2_data = [
        [
            Paragraph("<b>1. Paper-Based & Mental Bookkeeping</b>", bold_bullet_style),
            Paragraph("Dukas and mama mbogas rely on handwritten ledgers or memory. Over 60% of sales and expenses go untracked or miscalculated.", bullet_style)
        ],
        [
            Paragraph("<b>2. Confusion Between Cash Flow & Profit</b>", bold_bullet_style),
            Paragraph("Cash in the drawer is frequently mistaken for profit. Retailers fail to separate Cost of Goods Sold (COGS) from daily gross margin.", bullet_style)
        ],
        [
            Paragraph("<b>3. Frequent Stockouts of High-Velocity Staples</b>", bold_bullet_style),
            Paragraph("Essential staples like milk, bread, flour, and cooking oil run out abruptly, eroding customer loyalty and leading to lost daily revenue.", bullet_style)
        ],
        [
            Paragraph("<b>4. Excessive Complexity of Modern POS / ERPs</b>", bold_bullet_style),
            Paragraph("Traditional enterprise tools require expensive hardware, complex accounting knowledge, and desktop setups unsuited for kiosks.", bullet_style)
        ]
    ]
    t_p2 = Table(p2_data, colWidths=[260, 460])
    t_p2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.white),
        ('PADDING', (0,0), (-1,-1), 10),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor("#E5E7EB")),
    ]))
    story.append(t_p2)
    story.append(Spacer(1, 35))
    story.append(Paragraph("Slide 2 of 6 · DukaLens AI Proposal Deck", footer_style))
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 3: THE PROPOSED SOLUTION
    # =========================================================================
    story.append(Paragraph("The Solution: Conversational Retail Intelligence", slide_heading))
    story.append(Paragraph("Bridging the gap with accessible mobile AI grounded in authoritative business records.", slide_subheading))
    story.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceAfter=15))

    sol_data = [
        [
            Paragraph("<b>Natural Language Sales Logging (English & Kiswahili)</b>", bold_bullet_style),
            Paragraph("Speak or type naturally: <i>'Leo nimeuza maziwa 10, kila moja shilingi 60.'</i> Gemini extracts products, quantities, and prices automatically.", bullet_style)
        ],
        [
            Paragraph("<b>Strict Human-in-the-Loop Confirmation</b>", bold_bullet_style),
            Paragraph("The AI never silently writes to the database. Extracted transactions show calculated revenue, cost, profit, and stock before explicit user authorization.", bullet_style)
        ],
        [
            Paragraph("<b>Instant Financial Clarity & Daily Dashboard</b>", bold_bullet_style),
            Paragraph("Real-time metrics: Today's Revenue, COGS, Gross Profit, Recorded Expenses, Net Profit, and 7-day Weekly Target progress.", bullet_style)
        ],
        [
            Paragraph("<b>Grounded AI Business Adviser</b>", bold_bullet_style),
            Paragraph("Conversational agent powered by Google ADK that answers questions about restocking, margins, and sales trends using deterministic tools.", bullet_style)
        ]
    ]
    t_sol = Table(sol_data, colWidths=[270, 450])
    t_sol.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.white),
        ('PADDING', (0,0), (-1,-1), 10),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor("#E5E7EB")),
    ]))
    story.append(t_sol)
    story.append(Spacer(1, 35))
    story.append(Paragraph("Slide 3 of 6 · DukaLens AI Proposal Deck", footer_style))
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 4: TECHNOLOGY & WORKSHOP EXTENSION
    # =========================================================================
    story.append(Paragraph("Technology & Workshop Architecture", slide_heading))
    story.append(Paragraph("Extending the Google ADK & RAG morning codelab to real-world retail financial grounding.", slide_subheading))
    story.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceAfter=15))

    tech_data = [
        [
            Paragraph("<b>Google Agent Development Kit (ADK)</b>", bold_bullet_style),
            Paragraph("Leverages Google's official `LlmAgent`, `Runner`, and `InMemorySessionService` to manage reasoning, conversational turns, and tool calling.", bullet_style)
        ],
        [
            Paragraph("<b>Gemini 2.5 / 2.0 Flash</b>", bold_bullet_style),
            Paragraph("Sub-second multimodal reasoning model handling intent recognition, entity extraction, and conversational explanation.", bullet_style)
        ],
        [
            Paragraph("<b>Authoritative Tool-Based RAG</b>", bold_bullet_style),
            Paragraph("Extends coffee shop RAG to 10 registered Python tools: `get_profit_summary`, `get_restock_recommendations`, `get_sales_trend`, etc. LLM never invents numbers.", bullet_style)
        ],
        [
            Paragraph("<b>'How DukaLens Thinks' Transparency Panel</b>", bold_bullet_style),
            Paragraph("Visibly renders execution events, tool names called, arguments, and data sources, proving grounding to users and judges.", bullet_style)
        ]
    ]
    t_tech = Table(tech_data, colWidths=[270, 450])
    t_tech.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.white),
        ('PADDING', (0,0), (-1,-1), 10),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor("#E5E7EB")),
    ]))
    story.append(t_tech)
    story.append(Spacer(1, 35))
    story.append(Paragraph("Slide 4 of 6 · DukaLens AI Proposal Deck", footer_style))
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 5: BUILD SECURE AND SCALE
    # =========================================================================
    story.append(Paragraph("Theme Alignment: Build Secure and Scale", slide_heading))
    story.append(Paragraph("Concrete architectural decisions engineered into DukaLens AI.", slide_subheading))
    story.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceAfter=15))

    sec_data = [
        [
            Paragraph("<b>BUILD SECURE</b>", ParagraphStyle("H_Sec", parent=slide_subheading, textColor=c_primary)),
            Paragraph("<b>BUILD SCALE</b>", ParagraphStyle("H_Scale", parent=slide_subheading, textColor=c_primary))
        ],
        [
            Paragraph("• <b>Human-in-the-Loop Safeguard:</b> Natural language extractions are never committed automatically; explicit user confirmation is enforced.<br/>• <b>Authoritative Inventory Deduction:</b> Stock quantities are validated and decremented by Python logic, preventing negative stock.<br/>• <b>Session Isolation:</b> Every user session maintains an isolated in-memory copy of records, eliminating cross-tenant leakage.<br/>• <b>Server-Side Credentials:</b> Secrets handled via Google Cloud ADC; no API keys exposed to browser clients.", bullet_style),
            Paragraph("• <b>Serverless Cloud Run:</b> Packaged in a lightweight Docker container, auto-scaling from zero to handle regional traffic spikes effortlessly.<br/>• <b>Deterministic Tool Execution:</b> Calculations execute in sub-millisecond Python routines rather than expensive LLM compute.<br/>• <b>Multi-Tenant Storage Migration:</b> Clean separation of `DataStore` interface enables drop-in migration to Google Cloud Firestore with zero logic changes.", bullet_style)
        ]
    ]
    t_sec = Table(sec_data, colWidths=[360, 360])
    t_sec.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_bg_card),
        ('PADDING', (0,0), (-1,-1), 12),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#D1D5DB")),
        ('INNERGRID', (0,0), (-1,-1), 1, colors.HexColor("#E5E7EB")),
    ]))
    story.append(t_sec)
    story.append(Spacer(1, 35))
    story.append(Paragraph("Slide 5 of 6 · DukaLens AI Proposal Deck", footer_style))
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 6: COMMUNITY IMPACT & FUTURE ROADMAP
    # =========================================================================
    story.append(Paragraph("Community Impact & Scalability Roadmap", slide_heading))
    story.append(Paragraph("Empowering small merchants in Mombasa and transforming grassroots retail commerce.", slide_subheading))
    story.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceAfter=15))

    imp_data = [
        [
            Paragraph("<b>Grassroots Community Impact</b>", ParagraphStyle("H_Imp", parent=slide_subheading, textColor=c_primary)),
            Paragraph("<b>Future Growth & Integration Roadmap</b>", ParagraphStyle("H_Road", parent=slide_subheading, textColor=c_primary))
        ],
        [
            Paragraph("• <b>Financial Inclusion:</b> Transforms informal merchants from guesswork to verifiable profitability and clear margin awareness.<br/>• <b>Language Accessibility:</b> Native Kiswahili natural language lowers technical barriers for non-tech-savvy traders.<br/>• <b>Reduced Inventory Waste & Losses:</b> Proactive restock runway calculations prevent costly stockouts of daily perishables and staples.", bullet_style),
            Paragraph("• <b>Multimodal Notebook Scanning:</b> Gemini Vision integration to snap photos of handwritten ledgers and import past transactions.<br/>• <b>M-Pesa Till & Paybill Reconciliation:</b> Automatic parsing of M-Pesa business statements into verified sales records.<br/>• <b>Offline Android App (PWA / LiteRT):</b> On-device inference enabling rural dukas without steady internet to record sales continuously.", bullet_style)
        ]
    ]
    t_imp = Table(imp_data, colWidths=[360, 360])
    t_imp.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_bg_card),
        ('PADDING', (0,0), (-1,-1), 12),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#D1D5DB")),
        ('INNERGRID', (0,0), (-1,-1), 1, colors.HexColor("#E5E7EB")),
    ]))
    story.append(t_imp)
    story.append(Spacer(1, 35))
    story.append(Paragraph("Slide 6 of 6 · DukaLens AI Proposal Deck", footer_style))

    doc.build(story)
    print(f"Generated Proposal Deck PDF at: {OUTPUT_PDF}")

if __name__ == "__main__":
    generate_pdf()
