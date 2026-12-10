import streamlit as st

from src.data_loader import load_customer_360
from src.visualizations.customer_charts import (
    top_customers_chart,
    revenue_by_state_chart
)

from src.analytics.customer_metrics import (
    get_total_customers,
    get_total_revenue,
    get_avg_customer_value,
    get_avg_review_score
)

from src.analytics.customer_insights import (
    generate_customer_insights
)


def render_customer_page():

    st.header("👥 Customer Analytics")

    customer_df = load_customer_360()

    total_customers = get_total_customers(
        customer_df
    )

    total_revenue = get_total_revenue(
        customer_df
    )

    avg_customer_value = get_avg_customer_value(
        customer_df
    )

    avg_review_score = get_avg_review_score(
        customer_df
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Customers",
        f"{total_customers:,}"
    )

    col2.metric(
        "Revenue",
        f"${total_revenue:,.2f}"
    )

    col3.metric(
        "Avg Customer Value",
        f"${avg_customer_value:,.2f}"
    )

    col4.metric(
        "Avg Review Score",
        round(avg_review_score, 2)
    )

    st.divider()

    st.subheader(
        "Customer 360 Preview"
    )

    st.dataframe(
        customer_df.head(20),
        use_container_width=True
    )
    
    #TOP CUSTOMER
    st.subheader(
        "Top Customers"
    )

    fig = top_customers_chart(
        customer_df
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    
    #Revenue by state
    st.subheader(
        "Revenue by State"
    )

    fig = revenue_by_state_chart(
        customer_df
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    
    st.subheader(
        "Top 20 Customers"
    )

    top20 = (
        customer_df
        .sort_values(
            "total_spent",
            ascending=False
        )
        .head(20)
    )

    st.dataframe(
        top20,
        use_container_width=True
    )
    
    st.subheader(
        "Business Insight"
    )

    st.info(
        generate_customer_insights(
            customer_df
        )
    )