import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

import streamlit as st

from src.pages.customer_analytics import (
    render_customer_page
)
from src.pages.seller_analytics import (
    render_seller_page
)
from src.pages.review_analytics import (
    render_review_page
)
from src.pages.executive_dashboard import (
    render_executive_page
)
from src.pages.ai_insights import (
    render_ai_insights
)

st.set_page_config(
    page_title="Olist AI Business Assistant",
    layout="wide"
)

st.title("🛒 Olist AI Business Assistant")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "📊 Executive Dashboard",
        "👥 Customer Analytics",
        "🏪 Seller Analytics",
        "⭐ Review Analytics",
        "🤖 AI Insights"
    ]
)

with tab1:
    render_executive_page()

with tab2:
    render_customer_page()

with tab3:
    render_seller_page()

with tab4:
    render_review_page()

with tab5:
    render_ai_insights()