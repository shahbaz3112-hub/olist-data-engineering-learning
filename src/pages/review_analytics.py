import streamlit as st

from src.data_loader import (
    load_reviews
)

from src.analytics.review_metrics import (
    get_total_reviews,
    get_avg_review_score,
    get_positive_reviews,
    get_negative_reviews
)

from src.analytics.review_insights import (
    generate_review_insight
)

from src.visualizations.review_charts import (
    review_score_distribution,
    category_rating_chart
)


def render_review_page():

    st.header(
        "⭐ Review Analytics"
    )

    review_df = load_reviews()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Reviews",
        f"{get_total_reviews(review_df):,}"
    )

    col2.metric(
        "Average Score",
        round(
            get_avg_review_score(
                review_df
            ),
            2
        )
    )

    col3.metric(
        "Positive Reviews",
        f"{get_positive_reviews(review_df):,}"
    )

    col4.metric(
        "Negative Reviews",
        f"{get_negative_reviews(review_df):,}"
    )

    st.divider()

    st.subheader(
        "Review Explorer"
    )

    st.dataframe(
        review_df.head(50),
        use_container_width=True
    )
    
    st.divider()

    st.subheader(
        "Review Distribution"
    )

    st.plotly_chart(
        review_score_distribution(
            review_df
        ),
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "Highest Rated Categories"
    )

    st.plotly_chart(
        category_rating_chart(
            review_df
        ),
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "Business Insight"
    )

    st.info(
        generate_review_insight(
            review_df
        )
    )