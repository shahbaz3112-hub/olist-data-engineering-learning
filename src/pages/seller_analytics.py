import streamlit as st

from src.data_loader import (
    load_seller_performance
)

from src.analytics.seller_metrics import (
    get_total_sellers,
    get_total_sales,
    get_avg_seller_sales,
    get_avg_review_score
)

from src.analytics.seller_insights import (
    generate_seller_insight
)

from src.visualizations.seller_charts import (
    top_sellers_chart
)


def render_seller_page():

    st.header("🏪 Seller Analytics")

    seller_df = load_seller_performance()

    total_sellers = get_total_sellers(
        seller_df
    )

    total_sales = get_total_sales(
        seller_df
    )

    avg_sales = get_avg_seller_sales(
        seller_df
    )

    avg_review = get_avg_review_score(
        seller_df
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Sellers",
        f"{total_sellers:,}"
    )

    col2.metric(
        "Total Revenue",
        f"${total_sales:,.2f}"
    )

    col3.metric(
        "Avg Seller Revenue",
        f"${avg_sales:,.2f}"
    )

    col4.metric(
        "Avg Review Score",
        round(avg_review, 2)
    )

    st.divider()
    
    st.subheader(
        "Seller Performance"
    )

    st.dataframe(
        seller_df
        .sort_values(
            "total_sales",
            ascending=False
        )
        .head(20),
        use_container_width=True
    )
    
    st.divider()

    st.subheader(
        "Top Sellers"
    )

    fig = top_sellers_chart(
        seller_df
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    
    st.divider()
    
    st.subheader(
        "Business Insight"
    )

    st.info(
        generate_seller_insight(
            seller_df
        )
    )