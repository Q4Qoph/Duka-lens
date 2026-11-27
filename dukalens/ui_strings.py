"""
Bilingual UI Strings for DukaLens AI (English 🇬🇧 & Kiswahili 🇰🇪).
Provides clean, unparenthesized labels for decluttered, professional interface.
"""
from typing import Dict, Any

UI_STRINGS: Dict[str, Dict[str, str]] = {
    "en": {
        # App identity
        "app_title": "DukaLens AI",
        "app_tagline": "Your business records. Your business intelligence.",
        "location_badge": "Mwangaza Duka · Mombasa",
        
        # Tabs
        "tab_overview": "📊 Dashboard",
        "tab_record": "⚡ Smart POS",
        "tab_inventory": "📦 Inventory",
        "tab_adviser": "🤖 AI Business Adviser",

        # Metrics / Overview
        "today_revenue": "Today's Revenue",
        "today_cogs": "Cost of Goods (COGS)",
        "today_gross_profit": "Gross Profit",
        "today_net_profit": "Net Profit",
        "tx_today": "transactions recorded today",
        "gross_margin": "gross margin",
        "after_expenses": "after recorded operating expenses",
        "wholesale_cost": "wholesale inventory cost",
        "today_performance": "Today's Financial Summary",
        "sales_trend_title": "14-Day Sales & Profit Trajectory",
        "daily_revenue": "Daily Revenue",
        "top_sellers_title": "Top Selling Staples",
        "recent_sales_title": "Recent Sales Stream",
        "view_all": "View All",
        "low_stock_alert": "Low Stock Warning: {count} product(s) reached or fell below reorder threshold.",
        "low_stock_cta": "Review in Inventory or consult AI Adviser for restock recommendations.",
        
        # Table headers
        "col_product": "Product",
        "col_sku": "SKU",
        "col_category": "Category",
        "col_units_sold": "Units Sold",
        "col_revenue": "Revenue",
        "col_profit": "Gross Profit",
        "col_date": "Date",
        "col_time": "Time",
        "col_qty": "Qty",
        "col_price": "Unit Price",
        "col_cost": "Unit Cost",
        "col_total": "Total",
        "col_current_stock": "Current Stock",
        "col_reorder_level": "Reorder Level",
        "col_unit": "Unit",
        "col_status": "Status",

        # Smart POS
        "pos_header": "Conversational & Smart Sales Entry",
        "pos_sub": "Speak or type naturally in English or Kiswahili. DukaLens extracts details and generates a digital receipt slip for your review.",
        "quick_demos": "Try a Quick Demo Sale:",
        "input_label": "Enter Sale Statement:",
        "input_placeholder": "e.g., Sold 10 packets of milk at 60 each, or Leo nimeuza maziwa 10 kwa 60...",
        "btn_extract": "🔍 Process Sale Statement",
        "ticket_title": "Digital Sale Slip — Review & Confirm",
        "unit_cost_label": "Buying Cost per Unit:",
        "projected_profit_label": "Projected Gross Profit:",
        "current_stock_label": "Current Stock:",
        "remaining_stock_label": "Remaining Stock Post-Sale:",
        "btn_confirm_sale": "✅ Confirm & Record Sale",
        "btn_discard_ticket": "❌ Discard Ticket",
        "sale_confirmed_toast": "🎉 Sale confirmed! Receipt #{id} generated and stock updated.",
        "sale_discarded_info": "Sale ticket discarded.",
        "manual_entry_toggle": "Need direct entry? Open Manual Form",
        "manual_entry_title": "Direct Manual Sales Entry",
        "btn_manual_submit": "Record Sale Directly",

        # Inventory
        "inv_header": "Stock Health & Inventory Runway",
        "total_skus": "Total SKUs",
        "in_stock": "In Stock",
        "low_stock": "Low Stock",
        "out_of_stock": "Out of Stock",
        "stock_value": "Total Stock Value (Cost)",
        "restock_recs_title": "Priority Restock Action List",
        "suggested_order": "Suggested Order:",
        "estimated_capital": "Estimated Capital Required:",
        "daily_runway": "Inventory Runway:",
        "catalogue_title": "Master Inventory Catalogue",
        "search_catalogue": "Filter by product name, category, or SKU...",
        "quick_replenish_toggle": "Fast Stock Replenishment Form",
        "btn_replenish": "Add Stock Now",
        "replenish_success": "Restocked {name}! New inventory level: {qty} {unit}.",

        # AI Adviser
        "adviser_header": "DukaLens AI Business Adviser",
        "adviser_sub": "Grounding your retail decisions with Google ADK & Gemini. Answers are computed from authoritative shop records.",
        "quick_questions": "Suggested Merchant Questions:",
        "chat_placeholder": "Ask about sales trends, low stock, profits, target progress...",
        "grounding_box_title": "🛡️ How DukaLens Thinks (Execution Audit Trace)",
        "mode_label": "Agent Engine Mode:",
        "tools_label": "Grounded Tools Executed:",
        "sources_label": "Authoritative Sources Consulted:",
        "raw_trace_toggle": "Inspect Raw Technical Trace (ADK Event Log)",

        # Sidebar
        "sidebar_profile": "Merchant Profile",
        "sidebar_owner": "Owner:",
        "sidebar_location": "Location:",
        "sidebar_demo_date": "Demo Date:",
        "weekly_target_title": "Weekly Sales Target",
        "target_progress": "{pct}% achieved ({current} / {target})",
        "target_achieved": "🎉 Weekly target reached!",
        "target_remaining": "{amount} remaining to hit target",
        "demo_controls_title": "Sandbox Controls",
        "demo_info_text": "Live isolated session. Changes are scoped to your browser session and will not alter production records.",
        "btn_reset_data": "🔄 Reset Demo Data",
        "reset_success": "Demo session reset to baseline data!",
        "footer_tag": "DevFest Pwani 2026 · Retail & Commerce",
        "language_select": "Language / Lugha"
    },

    "sw": {
        # App identity
        "app_title": "DukaLens AI",
        "app_tagline": "Rekodi za biashara yako. Uelewa wa biashara yako.",
        "location_badge": "Mwangaza Duka · Mombasa",
        
        # Tabs
        "tab_overview": "📊 Dashibodi",
        "tab_record": "⚡ Rekodi Mauzo",
        "tab_inventory": "📦 Stoo ya Bidhaa",
        "tab_adviser": "🤖 Mshauri wa AI",

        # Metrics / Overview
        "today_revenue": "Mauzo ya Leo",
        "today_cogs": "Gharama ya Bidhaa (COGS)",
        "today_gross_profit": "Faida Ghafi",
        "today_net_profit": "Faida Halisi",
        "tx_today": "miamala iliyorekodiwa leo",
        "gross_margin": "kiwango cha faida",
        "after_expenses": "baada ya gharama za uendeshaji",
        "wholesale_cost": "gharama ya ununuzi wa jumla",
        "today_performance": "Muhtasari wa Fedha Leo",
        "sales_trend_title": "Mwenendo wa Mauzo na Faida (Siku 14)",
        "daily_revenue": "Mauzo ya Kila Siku",
        "top_sellers_title": "Bidhaa Zinazoongoza kwa Mauzo",
        "recent_sales_title": "Miamala ya Hivi Karibuni",
        "view_all": "Tazama Yote",
        "low_stock_alert": "Tahadhari ya Stoo: Bidhaa {count} zimefikia au ziko chini ya kiwango cha kuagiza.",
        "low_stock_cta": "Kagua kwenye Stoo au uliza Mshauri wa AI kwa mwongozo wa kuagiza.",
        
        # Table headers
        "col_product": "Bidhaa",
        "col_sku": "SKU",
        "col_category": "Kundi",
        "col_units_sold": "Zilizouzwa",
        "col_revenue": "Mauzo",
        "col_profit": "Faida Ghafi",
        "col_date": "Tarehe",
        "col_time": "Saa",
        "col_qty": "Idadi",
        "col_price": "Bei ya Kuuza",
        "col_cost": "Bei ya Kununua",
        "col_total": "Jumla",
        "col_current_stock": "Stock Iliyopo",
        "col_reorder_level": "Kiwango cha Agizo",
        "col_unit": "Kipimo",
        "col_status": "Hali",

        # Smart POS
        "pos_header": "Rekodi Mauzo kwa Mazungumzo ya Kawaida",
        "pos_sub": "Andika au sema kwa Kiswahili au Kiingereza. DukaLens itatambua bidhaa, idadi, na bei kisha kukuandalia risiti ya kuhakiki kabla ya kurekodi.",
        "quick_demos": "Mifano ya Mauzo ya Haraka:",
        "input_label": "Andika Maelezo ya Mauzo:",
        "input_placeholder": "Mfano: Leo nimeuza maziwa 10 kila moja shilingi 60, au mayai 5...",
        "btn_extract": "🔍 Chambua Maelezo ya Mauzo",
        "ticket_title": "Risiti ya Mauzo — Hakiki na Uthibitishe",
        "unit_cost_label": "Bei ya Kununua Dukani:",
        "projected_profit_label": "Makadirio ya Faida Ghafi:",
        "current_stock_label": "Stock Iliyopo Sasa:",
        "remaining_stock_label": "Stock Itakayobaki Baada ya Mauzo:",
        "btn_confirm_sale": "✅ Thibitisha na Rekodi Mauzo",
        "btn_discard_ticket": "❌ Futa / Kataa Risiti",
        "sale_confirmed_toast": "🎉 Mauzo yamethibitishwa! Risiti #{id} imeandaliwa na stoo imesasishwa.",
        "sale_discarded_info": "Risiti ya mauzo imefutwa.",
        "manual_entry_toggle": "Unataka kujaza mwenyewe? Fungua Fomu ya Moja kwa Moja",
        "manual_entry_title": "Rekodi Mauzo Moja kwa Moja",
        "btn_manual_submit": "Rekodi Mauzo Sasa",

        # Inventory
        "inv_header": "Afya ya Stoo na Muda wa Bidhaa Kubaki",
        "total_skus": "Jumla ya Bidhaa",
        "in_stock": "Zilizopo Stoo",
        "low_stock": "Zinazopungua",
        "out_of_stock": "Zilizoisha",
        "stock_value": "Thamani ya Stoo (Kununua)",
        "restock_recs_title": "Bidhaa Zinazohitaji Kuagizwa Haraka",
        "suggested_order": "Agizo Linalopendekezwa:",
        "estimated_capital": "Mtaji Unaohitajika:",
        "daily_runway": "Muda wa Stock Kubaki:",
        "catalogue_title": "Orodha Kamili ya Bidhaa za Duka",
        "search_catalogue": "Tafuta kwa jina la bidhaa, kundi au SKU...",
        "quick_replenish_toggle": "Fomu ya Haraka ya Kuongeza Stock",
        "btn_replenish": "Ongeza Stock Sasa",
        "replenish_success": "Stock ya {name} imeongezwa! Kiwango kipya: {qty} {unit}.",

        # AI Adviser
        "adviser_header": "Mshauri wa Biashara wa DukaLens AI",
        "adviser_sub": "Inaendeshwa na Google ADK & Gemini. Majibu yote yanakaguliwa kutoka kwenye kumbukumbu halisi za duka lako.",
        "quick_questions": "Maswali ya Haraka ya Duka:",
        "chat_placeholder": "Uliza kuhusu mwenendo wa mauzo, bidhaa zinazoisha, faida, lengo la wiki...",
        "grounding_box_title": "🛡️ Jinsi DukaLens Inavyofikiri (Uthibitisho wa Zana za Biashara)",
        "mode_label": "Mfumo wa Agent:",
        "tools_label": "Zana Halisi Zilizotumika:",
        "sources_label": "Vyanzo Halisi vya Taarifa:",
        "raw_trace_toggle": "Tazama Taarifa Kamili za Kiufundi (Event Log)",

        # Sidebar
        "sidebar_profile": "Taarifa za Duka",
        "sidebar_owner": "Mwenye Duka:",
        "sidebar_location": "Mahali:",
        "sidebar_demo_date": "Tarehe ya Demo:",
        "weekly_target_title": "Lengo la Mauzo ya Wiki",
        "target_progress": "{pct}% imefikiwa ({current} / {target})",
        "target_achieved": "🎉 Lengo la wiki limefikiwa!",
        "target_remaining": "Bado {amount} kufikia lengo",
        "demo_controls_title": "Marekebisho ya Majaribio",
        "demo_info_text": "Hii ni session ya majaribio (sandbox). Data unayoingiza haitaathiri watumiaji wengine.",
        "btn_reset_data": "🔄 Rudisha Data ya Mwanzo",
        "reset_success": "Data ya majaribio imerudishwa katika hali ya awali!",
        "footer_tag": "DevFest Pwani 2026 · Retail & Commerce",
        "language_select": "Language / Lugha"
    }
}


def t(key: str, lang: str = "en", **kwargs: Any) -> str:
    """Translates a UI key into English or Kiswahili, interpolating format arguments if provided."""
    target_dict = UI_STRINGS.get(lang, UI_STRINGS["en"])
    template = target_dict.get(key, UI_STRINGS["en"].get(key, key))
    if kwargs:
        try:
            return template.format(**kwargs)
        except Exception:
            return template
    return template
