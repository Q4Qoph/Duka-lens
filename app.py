"""
DukaLens AI — Mobile-First Intelligent Retail Management Assistant
Pre-DevFest Pwani 2026 | Retail & Commerce Builders Challenge
Theme: Build Secure and Scale
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

from dukalens.config import APP_NAME, TAGLINE, CURRENCY
from dukalens.data_store import DataStore
from dukalens.business_service import (
    calculate_kpis,
    get_sales_trends,
    get_top_selling_products,
    get_restock_recommendations,
)
from dukalens.business_tools import DukaLensTools
from dukalens.agent import DukaLensAgent
from dukalens.transaction_parser import TransactionParser
from dukalens.ui_strings import t

# -----------------------------------------------------------------------------
# 1. Page Configuration
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="DukaLens AI — Intelligent Retail Management",
    page_icon="🏪",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------------------
# 2. Modern Minimalist Design System (Custom CSS)
# -----------------------------------------------------------------------------
st.markdown("""
<style>
    /* Global & Typography */
    :root {
        --brand-green: #0F5132;
        --brand-emerald: #15803D;
        --brand-mint: #ECFDF5;
        --text-main: #0F172A;
        --text-muted: #64748B;
        --card-bg: #FFFFFF;
        --border-color: #E2E8F0;
    }
    
    /* Clean Top Header */
    .dl-header {
        background: linear-gradient(135deg, #0F5132 0%, #15803D 100%);
        color: white;
        padding: 1.25rem 1.75rem;
        border-radius: 14px;
        margin-bottom: 1.25rem;
        box-shadow: 0 4px 12px -2px rgba(15, 81, 50, 0.15);
    }
    .dl-header h2 {
        margin: 0;
        font-size: 1.85rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: white !important;
    }
    .dl-header p {
        margin: 0.25rem 0 0 0;
        opacity: 0.92;
        font-size: 0.95rem;
    }

    /* Metric Cards */
    .dl-metric-card {
        background-color: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 1.1rem 1.25rem;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.04);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
        height: 100%;
    }
    .dl-metric-card:hover {
        box-shadow: 0 4px 10px -1px rgba(0, 0, 0, 0.08);
    }
    .dl-metric-label {
        font-size: 0.8rem;
        color: var(--text-muted);
        text-transform: uppercase;
        font-weight: 700;
        letter-spacing: 0.05em;
        margin-bottom: 0.35rem;
    }
    .dl-metric-val {
        font-size: 1.65rem;
        font-weight: 800;
        color: var(--text-main);
        line-height: 1.2;
    }
    .dl-metric-pill {
        display: inline-block;
        font-size: 0.78rem;
        font-weight: 600;
        padding: 2px 8px;
        border-radius: 9999px;
        margin-top: 0.35rem;
    }
    .dl-pill-green {
        background-color: #DCFCE7;
        color: #166534;
    }
    .dl-pill-gray {
        background-color: #F1F5F9;
        color: #475569;
    }
    .dl-pill-amber {
        background-color: #FEF3C7;
        color: #92400E;
    }

    /* Alert Banner */
    .dl-alert-box {
        background-color: #FFFBEB;
        border: 1px solid #FDE68A;
        border-left: 5px solid #F59E0B;
        color: #92400E;
        padding: 0.9rem 1.2rem;
        border-radius: 10px;
        margin-bottom: 1.25rem;
        font-size: 0.9rem;
        line-height: 1.4;
    }

    /* Digital Receipt Slip */
    .dl-receipt-slip {
        background: #FFFFFF;
        border: 1.5px dashed #CBD5E1;
        border-radius: 12px;
        padding: 1.25rem 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    .dl-receipt-header {
        text-align: center;
        border-bottom: 1px solid #E2E8F0;
        padding-bottom: 0.75rem;
        margin-bottom: 1rem;
    }
    .dl-receipt-row {
        display: flex;
        justify-content: space-between;
        padding: 0.4rem 0;
        font-size: 0.92rem;
        border-bottom: 1px dashed #F1F5F9;
    }
    .dl-receipt-total {
        display: flex;
        justify-content: space-between;
        padding: 0.75rem 0 0.25rem 0;
        font-size: 1.15rem;
        font-weight: 800;
        color: #0F5132;
        border-top: 2px solid #E2E8F0;
        margin-top: 0.5rem;
    }

    /* Restock Recommendation Card */
    .dl-restock-item {
        background: white;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #EF4444;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.75rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.03);
    }

    /* Execution Trace Pill */
    .dl-trace-pill {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 0.5rem 0.85rem;
        font-size: 0.82rem;
        color: #334155;
        margin-bottom: 0.5rem;
    }

    /* Tabs Clean Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        border-bottom: 1px solid #E2E8F0;
        padding-bottom: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 8px 18px;
        border-radius: 8px;
        font-weight: 600;
        color: #475569;
        font-size: 0.95rem;
    }
    .stTabs [aria-selected="true"] {
        background-color: #F0FDF4 !important;
        color: #15803D !important;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 3. Session State Initialization
# -----------------------------------------------------------------------------
if "store" not in st.session_state:
    st.session_state.store = DataStore()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "parsed_transaction" not in st.session_state:
    st.session_state.parsed_transaction = None

if "lang" not in st.session_state:
    st.session_state.lang = "en"

store: DataStore = st.session_state.store
agent = DukaLensAgent(store, session_id="user_session")
parser = TransactionParser(store)
profile = store.get_profile()
kpis = calculate_kpis(store)

# -----------------------------------------------------------------------------
# 4. Sidebar: Profile, Weekly Target & Sandbox Controls
# -----------------------------------------------------------------------------
with st.sidebar:
    # Language Switcher
    st.markdown(f"**🌐 {t('language_select', st.session_state.lang)}**")
    lang_col1, lang_col2 = st.columns(2)
    with lang_col1:
        if st.button("🇬🇧 English", use_container_width=True, type="primary" if st.session_state.lang == "en" else "secondary"):
            st.session_state.lang = "en"
            st.rerun()
    with lang_col2:
        if st.button("🇰🇪 Kiswahili", use_container_width=True, type="primary" if st.session_state.lang == "sw" else "secondary"):
            st.session_state.lang = "sw"
            st.rerun()

    lang = st.session_state.lang

    st.divider()

    # Shop Profile Card
    st.markdown(f"### 🏪 **{profile.get('name', 'Mwangaza Duka')}**")
    st.caption(f"📍 {profile.get('location', 'Mombasa, Kenya')}")
    st.caption(f"👤 {t('sidebar_owner', lang)} **{profile.get('owner', 'Amina Mwangi')}**")
    st.caption(f"📅 {t('sidebar_demo_date', lang)} **{store.metadata.get('demo_date', '2026-11-27')}**")

    st.divider()

    # Weekly Sales Target
    st.markdown(f"#### 🎯 {t('weekly_target_title', lang)}")
    pct = min(100.0, kpis["target_progress_pct"])
    st.progress(pct / 100.0)
    st.write(t("target_progress", lang, pct=kpis["target_progress_pct"], current=f"{CURRENCY} {kpis['week_revenue']:,.0f}", target=f"{kpis['weekly_target']:,.0f}"))
    
    if kpis["target_shortfall"] > 0:
        st.caption(t("target_remaining", lang, amount=f"{CURRENCY} {kpis['target_shortfall']:,.0f}"))
    else:
        st.success(t("target_achieved", lang))

    st.divider()

    # Sandbox Isolation & Controls
    st.markdown(f"#### ⚡ {t('demo_controls_title', lang)}")
    st.info(f"💡 {t('demo_info_text', lang)}")
    if st.button(t("btn_reset_data", lang), use_container_width=True):
        store.reset()
        st.session_state.chat_history = []
        st.session_state.parsed_transaction = None
        st.success(t("reset_success", lang))
        st.rerun()

    st.caption(f"🏆 {t('footer_tag', lang)}")
    st.caption("Powered by Google Antigravity & Google ADK")

# -----------------------------------------------------------------------------
# 5. Top Brand Header
# -----------------------------------------------------------------------------
st.markdown(f"""
<div class="dl-header">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
        <div>
            <h2>🏪 {t('app_title', lang)}</h2>
            <p>{t('app_tagline', lang)}</p>
        </div>
        <div style="background: rgba(255,255,255,0.22); padding: 6px 14px; border-radius: 20px; font-size: 0.85rem; font-weight: 600; margin-top: 0.5rem;">
            🟢 {t('location_badge', lang)} · Live Demo
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 6. Tab Navigation
# -----------------------------------------------------------------------------
tab_overview, tab_record, tab_inventory, tab_adviser = st.tabs([
    t("tab_overview", lang),
    t("tab_record", lang),
    t("tab_inventory", lang),
    t("tab_adviser", lang)
])


# =============================================================================
# TAB 1: BUSINESS OVERVIEW (DASHBOARD)
# =============================================================================
with tab_overview:
    # Inventory Alert Banner if Low Stock Exists
    if kpis["low_stock_count"] > 0:
        st.markdown(f"""
        <div class="dl-alert-box">
            ⚠️ <strong>{t('low_stock_alert', lang, count=kpis['low_stock_count'])}</strong><br/>
            <span>{t('low_stock_cta', lang)}</span>
        </div>
        """, unsafe_allow_html=True)

    # 4 Clean Metric Cards
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""
        <div class="dl-metric-card">
            <div class="dl-metric-label">{t('today_revenue', lang)}</div>
            <div class="dl-metric-val">{CURRENCY} {kpis['today_revenue']:,.2f}</div>
            <div class="dl-metric-pill dl-pill-gray">{kpis['today_tx_count']} {t('tx_today', lang)}</div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="dl-metric-card">
            <div class="dl-metric-label">{t('today_cogs', lang)}</div>
            <div class="dl-metric-val">{CURRENCY} {kpis['today_cogs']:,.2f}</div>
            <div class="dl-metric-pill dl-pill-gray">{t('wholesale_cost', lang)}</div>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        margin_pct = round((kpis['today_gross_profit'] / kpis['today_revenue'] * 100), 1) if kpis['today_revenue'] > 0 else 0.0
        st.markdown(f"""
        <div class="dl-metric-card">
            <div class="dl-metric-label">{t('today_gross_profit', lang)}</div>
            <div class="dl-metric-val" style="color: #0F5132;">{CURRENCY} {kpis['today_gross_profit']:,.2f}</div>
            <div class="dl-metric-pill dl-pill-green">{margin_pct}% {t('gross_margin', lang)}</div>
        </div>
        """, unsafe_allow_html=True)
    with c4:
        st.markdown(f"""
        <div class="dl-metric-card">
            <div class="dl-metric-label">{t('today_net_profit', lang)}</div>
            <div class="dl-metric-val" style="color: #1E40AF;">{CURRENCY} {kpis['today_net_profit_after_expenses']:,.2f}</div>
            <div class="dl-metric-pill dl-pill-gray">{t('after_expenses', lang)}</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    # Visual Section: 14-Day Sales & Profit Trends + Top Sellers
    col_chart, col_top = st.columns([1.65, 1.0])

    with col_chart:
        st.markdown(f"#### 📈 {t('sales_trend_title', lang)}")
        trends = get_sales_trends(store, days=14)
        df_trends = pd.DataFrame(trends)
        
        fig = px.bar(
            df_trends,
            x="date",
            y="revenue",
            labels={"date": t("col_date", lang), "revenue": f"{t('col_revenue', lang)} ({CURRENCY})"},
            color_discrete_sequence=["#15803D"]
        )
        fig.add_scatter(
            x=df_trends["date"],
            y=df_trends["gross_profit"],
            mode="lines+markers",
            name=t("today_gross_profit", lang),
            line=dict(color="#059669", width=3)
        )
        fig.update_layout(
            margin=dict(l=15, r=15, t=15, b=15),
            height=310,
            hovermode="x unified",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_top:
        st.markdown(f"#### 🏆 {t('top_sellers_title', lang)}")
        top_sellers = get_top_selling_products(store, limit=5)
        df_top = pd.DataFrame(top_sellers)[["product_name", "units_sold", "revenue", "gross_profit"]]
        df_top.columns = [
            t("col_product", lang),
            t("col_units_sold", lang),
            f"{t('col_revenue', lang)} ({CURRENCY})",
            f"{t('col_profit', lang)} ({CURRENCY})"
        ]
        st.dataframe(
            df_top.style.format({
                f"{t('col_revenue', lang)} ({CURRENCY})": "{:,.2f}",
                f"{t('col_profit', lang)} ({CURRENCY})": "{:,.2f}"
            }),
            use_container_width=True,
            hide_index=True,
            height=280
        )

    # Recent Transactions Table
    st.markdown(f"#### 🧾 {t('recent_sales_title', lang)}")
    recent_txs = store.get_transactions()[-8:]
    recent_txs.reverse()
    df_recent = pd.DataFrame(recent_txs)[["date", "time", "product_name", "quantity", "unit_price", "total_revenue", "gross_profit"]]
    df_recent.columns = [
        t("col_date", lang),
        t("col_time", lang),
        t("col_product", lang),
        t("col_qty", lang),
        f"{t('col_price', lang)} ({CURRENCY})",
        f"{t('col_total', lang)} ({CURRENCY})",
        f"{t('col_profit', lang)} ({CURRENCY})"
    ]
    st.dataframe(
        df_recent.style.format({
            f"{t('col_price', lang)} ({CURRENCY})": "{:,.2f}",
            f"{t('col_total', lang)} ({CURRENCY})": "{:,.2f}",
            f"{t('col_profit', lang)} ({CURRENCY})": "{:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )


# =============================================================================
# TAB 2: SMART POS (RECORD SALE)
# =============================================================================
with tab_record:
    st.markdown(f"### ⚡ {t('pos_header', lang)}")
    st.caption(t("pos_sub", lang))

    # Clean Demo Quick-Pills
    st.markdown(f"**{t('quick_demos', lang)}**")
    p1, p2, p3 = st.columns(3)
    preset_choice = ""
    with p1:
        if st.button("🥛 10 Milk @ KES 60", use_container_width=True):
            preset_choice = "Leo nimeuza maziwa 10, kila moja shilingi 60." if lang == "sw" else "Sold 10 packets of fresh milk at 60 shillings each."
    with p2:
        if st.button("🍞 5 White Bread @ KES 65", use_container_width=True):
            preset_choice = "Nimeuza mikate 5 ya white bread kwa shilingi 65 kila moja." if lang == "sw" else "Sold 5 loaves of white bread at 65 shillings each."
    with p3:
        if st.button("🍳 12 Eggs @ KES 20", use_container_width=True):
            preset_choice = "Nimeuza mayai 12 kwa shilingi 20 kila moja." if lang == "sw" else "Sold 12 eggs at 20 shillings each."

    # Input Form
    with st.form("smart_sale_form"):
        user_sale_input = st.text_input(
            t("input_label", lang),
            value=preset_choice,
            placeholder=t("input_placeholder", lang)
        )
        submit_parse = st.form_submit_button(t("btn_extract", lang), use_container_width=True, type="primary")

    if submit_parse or (preset_choice and not st.session_state.parsed_transaction):
        input_to_parse = user_sale_input or preset_choice
        if input_to_parse:
            with st.spinner("DukaLens AI is extracting sale entities & checking inventory..."):
                parsed = parser.parse_transaction(input_to_parse)
                st.session_state.parsed_transaction = parsed

    # Confirmation Preview: Digital Receipt Slip
    parsed = st.session_state.parsed_transaction
    if parsed and parsed.get("success"):
        st.markdown(f"#### 🧾 {t('ticket_title', lang)}")

        if parsed.get("validation_errors"):
            for err in parsed["validation_errors"]:
                st.error(f"⚠️ {err}")

        # Clean Slip Container
        rem = parsed.get('remaining_stock')
        rem_str = f"{rem} {parsed.get('unit', '')}" if rem is not None else "N/A"
        rem_badge_color = "#166534" if (rem is not None and rem > 5) else "#DC2626"

        st.markdown(f"""
        <div class="dl-receipt-slip">
            <div class="dl-receipt-header">
                <span style="font-size: 0.85rem; color: #64748B; font-weight: 700; letter-spacing: 0.05em;">DIGITAL SALE SLIP · VERIFICATION REQUIRED</span>
                <div style="font-size: 1.25rem; font-weight: 800; color: #0F5132; margin-top: 4px;">{parsed['product_name']}</div>
                <span style="font-size: 0.8rem; background: #F1F5F9; padding: 2px 8px; border-radius: 6px; color: #475569;">SKU: {parsed.get('matched_sku', 'N/A')}</span>
            </div>
            <div class="dl-receipt-row">
                <span>{t('col_qty', lang)}:</span>
                <strong>{parsed['quantity']} {parsed.get('unit', '')}</strong>
            </div>
            <div class="dl-receipt-row">
                <span>{t('col_price', lang)}:</span>
                <strong>{CURRENCY} {parsed['unit_price']:,.2f}</strong>
            </div>
            <div class="dl-receipt-row">
                <span>{t('unit_cost_label', lang)}</span>
                <span style="color: #64748B;">{CURRENCY} {parsed['unit_cost']:,.2f}</span>
            </div>
            <div class="dl-receipt-row">
                <span>{t('projected_profit_label', lang)}</span>
                <strong style="color: #15803D;">+{CURRENCY} {parsed['projected_gross_profit']:,.2f}</strong>
            </div>
            <div class="dl-receipt-row">
                <span>{t('current_stock_label', lang)}</span>
                <span>{parsed['current_stock']} {parsed.get('unit', '')}</span>
            </div>
            <div class="dl-receipt-row">
                <span>{t('remaining_stock_label', lang)}</span>
                <strong style="color: {rem_badge_color};">{rem_str}</strong>
            </div>
            <div class="dl-receipt-total">
                <span>{t('col_total', lang)} ({t('col_revenue', lang)}):</span>
                <span>{CURRENCY} {parsed['total_revenue']:,.2f}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if parsed.get("can_confirm"):
            c_yes, c_no = st.columns([1, 1])
            with c_yes:
                if st.button(t("btn_confirm_sale", lang), type="primary", use_container_width=True):
                    try:
                        new_tx = store.record_sale(
                            product_sku=parsed["matched_sku"],
                            quantity=parsed["quantity"],
                            unit_price=parsed["unit_price"],
                            notes=f"Recorded via DukaLens Smart POS: '{parsed['raw_text']}'"
                        )
                        st.session_state.parsed_transaction = None
                        st.balloons()
                        st.success(t("sale_confirmed_toast", lang, id=new_tx['id']))
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
            with c_no:
                if st.button(t("btn_discard_ticket", lang), use_container_width=True):
                    st.session_state.parsed_transaction = None
                    st.info(t("sale_discarded_info", lang))
                    st.rerun()

    st.write("")

    # Direct Manual Entry Fallback in Clean Expander
    with st.expander(f"📝 {t('manual_entry_toggle', lang)}"):
        with st.form("manual_sale_form"):
            prods = store.get_products()
            prod_names = [f"{p['name']} ({CURRENCY} {p['selling_price']}) — Stock: {p['current_stock']} {p['unit']}" for p in prods]
            selected_idx = st.selectbox(t("select_product", lang), range(len(prods)), format_func=lambda i: prod_names[i])
            m_qty = st.number_input(t("col_qty", lang), min_value=1, max_value=200, value=1)
            m_price = st.number_input(f"{t('col_price', lang)} ({CURRENCY}):", min_value=1.0, value=float(prods[selected_idx]["selling_price"]))
            m_submit = st.form_submit_button(t("btn_manual_submit", lang), use_container_width=True)

            if m_submit:
                chosen_prod = prods[selected_idx]
                try:
                    new_tx = store.record_sale(
                        product_sku=chosen_prod["sku"],
                        quantity=int(m_qty),
                        unit_price=float(m_price),
                        notes="Direct Manual Entry"
                    )
                    st.success(t("sale_confirmed_toast", lang, id=new_tx['id']))
                    st.rerun()
                except Exception as e:
                    st.error(str(e))


# =============================================================================
# TAB 3: INVENTORY & RESTOCK
# =============================================================================
with tab_inventory:
    st.markdown(f"### 📦 {t('inv_header', lang)}")

    products = store.get_products()
    low_stock = [p for p in products if p["current_stock"] <= p["reorder_threshold"]]
    out_of_stock = [p for p in products if p["current_stock"] == 0]

    # Inventory KPI Strip
    ic1, ic2, ic3, ic4 = st.columns(4)
    with ic1:
        st.markdown(f"""
        <div class="dl-metric-card">
            <div class="dl-metric-label">{t('total_skus', lang)}</div>
            <div class="dl-metric-val">{len(products)}</div>
            <div class="dl-metric-pill dl-pill-gray">{len(products) - len(low_stock)} healthy</div>
        </div>
        """, unsafe_allow_html=True)
    with ic2:
        st.markdown(f"""
        <div class="dl-metric-card">
            <div class="dl-metric-label">{t('out_of_stock', lang)}</div>
            <div class="dl-metric-val" style="color: {'#DC2626' if len(out_of_stock) > 0 else '#166534'};">{len(out_of_stock)}</div>
            <div class="dl-metric-pill {'dl-pill-amber' if len(out_of_stock) > 0 else 'dl-pill-green'}">{'Requires immediate reorder' if len(out_of_stock) > 0 else 'All SKUs active'}</div>
        </div>
        """, unsafe_allow_html=True)
    with ic3:
        st.markdown(f"""
        <div class="dl-metric-card">
            <div class="dl-metric-label">{t('low_stock', lang)}</div>
            <div class="dl-metric-val" style="color: {'#D97706' if len(low_stock) > 0 else '#166534'};">{len(low_stock)}</div>
            <div class="dl-metric-pill {'dl-pill-amber' if len(low_stock) > 0 else 'dl-pill-green'}">{'Below reorder threshold' if len(low_stock) > 0 else 'Optimal stock levels'}</div>
        </div>
        """, unsafe_allow_html=True)
    with ic4:
        st.markdown(f"""
        <div class="dl-metric-card">
            <div class="dl-metric-label">{t('stock_value', lang)}</div>
            <div class="dl-metric-val">{CURRENCY} {kpis['total_stock_cost_value']:,.2f}</div>
            <div class="dl-metric-pill dl-pill-gray">{t('wholesale_cost', lang)}</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    # Restock Recommendations
    recs = get_restock_recommendations(store)
    if recs:
        st.markdown(f"#### 🚨 {t('restock_recs_title', lang)}")
        for r in recs:
            urgency_color = "#DC2626" if r['urgency'] in ["EMERGENCY", "CRITICAL"] else "#F59E0B"
            st.markdown(f"""
            <div class="dl-restock-item" style="border-left-color: {urgency_color};">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <strong style="font-size: 1rem; color: #0F172A;">{r['product_name']} <span style="font-weight: 400; color: #64748B;">({r['category']})</span></strong>
                    <span style="background-color: #FEE2E2; color: #991B1B; padding: 2px 10px; border-radius: 9999px; font-size: 0.75rem; font-weight: 700;">{r['urgency']}</span>
                </div>
                <div style="font-size: 0.88rem; color: #475569; margin-top: 6px;">
                    {r['reasoning']}
                </div>
                <div style="margin-top: 8px; font-size: 0.88rem; display: flex; gap: 18px; flex-wrap: wrap;">
                    <span>👉 {t('suggested_order', lang)} <strong>{r['suggested_reorder_units']} {r['unit']}</strong></span>
                    <span>💰 {t('estimated_capital', lang)} <strong>{CURRENCY} {r['estimated_restock_cost']:,.2f}</strong></span>
                    <span>⏳ {t('daily_runway', lang)} <strong>{r['estimated_days_runway']} days</strong></span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Master Product Catalogue Table
    st.markdown(f"#### 📋 {t('catalogue_title', lang)}")
    df_inv = pd.DataFrame(products)[[
        "sku", "name", "category", "cost_price", "selling_price", "current_stock", "reorder_threshold", "unit"
    ]]
    df_inv["status"] = df_inv.apply(
        lambda row: "🔴 OUT OF STOCK" if row["current_stock"] == 0
        else ("🟡 LOW STOCK" if row["current_stock"] <= row["reorder_threshold"] else "🟢 IN STOCK"),
        axis=1
    )
    df_inv.columns = [
        t("col_sku", lang),
        t("col_product", lang),
        t("col_category", lang),
        f"{t('col_cost', lang)} ({CURRENCY})",
        f"{t('col_price', lang)} ({CURRENCY})",
        t("col_current_stock", lang),
        t("col_reorder_level", lang),
        t("col_unit", lang),
        t("col_status", lang)
    ]

    st.dataframe(
        df_inv.style.format({
            f"{t('col_cost', lang)} ({CURRENCY})": "{:,.2f}",
            f"{t('col_price', lang)} ({CURRENCY})": "{:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

    # Fast Replenishment Form
    with st.expander(f"➕ {t('quick_replenish_toggle', lang)}"):
        with st.form("restock_drawer_form"):
            prod_options = [f"{p['sku']} — {p['name']} (Stock: {p['current_stock']} {p['unit']})" for p in products]
            r_idx = st.selectbox(t("select_product", lang), range(len(products)), format_func=lambda i: prod_options[i])
            r_qty = st.number_input(t("col_qty", lang), min_value=1, max_value=1000, value=20)
            r_submit = st.form_submit_button(t("btn_replenish", lang), use_container_width=True, type="primary")

            if r_submit:
                sel_p = products[r_idx]
                updated = store.restock_product(sel_p["sku"], int(r_qty))
                st.success(t("replenish_success", lang, name=updated['name'], qty=updated['current_stock'], unit=updated['unit']))
                st.rerun()


# =============================================================================
# TAB 4: AI BUSINESS ADVISER (GOOGLE ADK AGENT & GROUNDED TOOLS)
# =============================================================================
with tab_adviser:
    st.markdown(f"### 🤖 {t('adviser_header', lang)}")
    st.caption(t("adviser_sub", lang))

    # Suggested Prompts (Language Aware)
    st.markdown(f"**{t('quick_questions', lang)}**")
    sq1, sq2, sq3 = st.columns(3)
    chosen_prompt = None

    if lang == "en":
        with sq1:
            if st.button("🛒 Which items should I restock & why?", use_container_width=True):
                chosen_prompt = "Which items should I restock and why?"
        with sq2:
            if st.button("💰 What is my net profit today?", use_container_width=True):
                chosen_prompt = "What is my net profit today?"
        with sq3:
            if st.button("🎯 Will I reach my weekly sales target?", use_container_width=True):
                chosen_prompt = "Will I reach my weekly sales target?"
    else:
        with sq1:
            if st.button("🛒 Ni bidhaa gani ninahitaji kuongeza?", use_container_width=True):
                chosen_prompt = "Ni bidhaa gani ninahitaji kuongeza dukani na kwa nini?"
        with sq2:
            if st.button("💰 Nimepata faida gani leo?", use_container_width=True):
                chosen_prompt = "Nimepata faida gani leo?"
        with sq3:
            if st.button("🎯 Je, ninaelekea kufikia lengo la wiki?", use_container_width=True):
                chosen_prompt = "Je, ninaelekea kufikia lengo langu la mauzo ya wiki?"

    st.divider()

    # Chat Conversation History
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if "trace" in msg and msg["trace"]:
                trace = msg["trace"]
                with st.expander(t("grounding_box_title", lang), expanded=False):
                    st.markdown(f"**{t('mode_label', lang)}** `{trace.get('mode', 'google_adk')}`")
                    st.markdown(f"**{t('sources_label', lang)}** {', '.join(trace.get('data_sources', ['Authoritative DataStore']))}")
                    
                    tools_executed = trace.get('tools_called', [])
                    if tools_executed:
                        st.markdown(f"**{t('tools_label', lang)}**")
                        for t_name in tools_executed:
                            st.markdown(f"- 🔧 `{t_name}` *(Authoritative DataStore)*")
                    
                    # Technical Raw Event Inspector (Cleanly collapsed)
                    if trace.get("tool_traces"):
                        with st.expander(t("raw_trace_toggle", lang), expanded=False):
                            st.json(trace["tool_traces"])

    # User Chat Input
    user_q = st.chat_input(t("chat_placeholder", lang)) or chosen_prompt

    if user_q:
        # Append User Message
        st.session_state.chat_history.append({"role": "user", "content": user_q})
        with st.chat_message("user"):
            st.markdown(user_q)

        # Agent Query Execution
        with st.chat_message("assistant"):
            with st.spinner("DukaLens AI is querying shop records with Google ADK tools..."):
                response_data = agent.query(user_q)
                answer_text = response_data["answer"]
                st.markdown(answer_text)

                # Formatted Grounding Inspector Panel
                with st.expander(t("grounding_box_title", lang), expanded=True):
                    st.markdown(f"**{t('mode_label', lang)}** `{response_data.get('mode', 'google_adk')}`")
                    st.markdown(f"**{t('sources_label', lang)}** {', '.join(response_data.get('data_sources', ['Authoritative DataStore']))}")
                    
                    tools_executed = response_data.get("tools_called", [])
                    if tools_executed:
                        st.markdown(f"**{t('tools_label', lang)}**")
                        for t_name in tools_executed:
                            st.markdown(f"- 🔧 `{t_name}` *(Authoritative DataStore)*")

                    # Technical Event Inspector
                    if response_data.get("tool_traces"):
                        with st.expander(t("raw_trace_toggle", lang), expanded=False):
                            st.json(response_data["tool_traces"])

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer_text,
            "trace": response_data
        })
