import streamlit as st

from src.data_loader import (
    load_customer_360,
    load_seller_performance,
    load_reviews
)


def render_executive_page():

    st.header("📊 Executive Dashboard")

    customer_df = load_customer_360()

    seller_df = load_seller_performance()

    review_df = load_reviews()

    total_customers = len(customer_df)

    total_revenue = customer_df[
        "total_spent"
    ].sum()

    total_sellers = len(seller_df)

    avg_review_score = review_df[
        "review_score"
    ].mean()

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
        "Sellers",
        f"{total_sellers:,}"
    )

    col4.metric(
        "Avg Review Score",
        round(avg_review_score, 2)
    )
    
    st.divider()

    st.subheader(
        "Executive Summary"
    )

    st.success(
        f"""
        The platform currently serves
        {total_customers:,} customers
        through {total_sellers:,} sellers,
        generating approximately
        ${total_revenue:,.2f}
        in revenue with an average
        review score of
        {avg_review_score:.2f}.
        """
    )
    
    st.divider()

    st.subheader(
        "Top Customers"
    )

    st.dataframe(
        customer_df
        .sort_values(
            "total_spent",
            ascending=False
        )
        .head(5),
        use_container_width=True
    )
    
    st.divider()

    st.subheader(
        "Top Sellers"
    )

    st.dataframe(
        seller_df
        .sort_values(
            "total_sales",
            ascending=False
        )
        .head(5),
        use_container_width=True
    )