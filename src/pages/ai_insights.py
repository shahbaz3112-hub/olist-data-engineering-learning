import streamlit as st

from src.data_loader import (
    load_customer_360,
    load_seller_performance,
    load_reviews
)
from src.ai.business_insights import (
    generate_executive_summary
)
from src.ai.review_ai import (
    analyze_reviews
)

from src.ai.router import (
    is_review_question
)

from src.ai.chat_assistant import (
    general_chat
)

from src.ai.review_assistant import (
    review_analysis
)

def render_ai_insights():

    st.header(
        "🤖 AI Business Insights"
    )

    customer_df = load_customer_360()

    seller_df = load_seller_performance()

    review_df = load_reviews()

    summary = generate_executive_summary(
        customer_df,
        seller_df,
        review_df
    )

    st.info(summary)
    
    query = st.text_input(
    "Ask about customer reviews"
)   
    if query:
        query = query.lower()

    if "negative" in query:
        negative_reviews = (
            review_df[
                review_df["review_score"] <= 2
            ]
        )

        st.dataframe(
            negative_reviews.head(20)
        )

    elif "positive" in query:
        positive_reviews = (
            review_df[
                review_df["review_score"] >= 4
            ]
        )

        st.dataframe(
            positive_reviews.head(20)
        )

    elif "summary" in query:
        st.success(
            summarize_review_stats(
                review_df
            )
        )

    else:
        st.warning(
            "Question not supported yet."
        )
    
    st.subheader(
        "🤖 Hi I am Oliva, how can I help you today :)"
    )

    user_question = st.text_area(
        "Ask the AI Assistant"
    )
    
    if user_question:
        with st.spinner(
            "Thinking..."
        ):
            if is_review_question(
                user_question
            ):
                response = (
                    review_analysis(
                        review_df,
                        user_question
                    )
                )

            else:
                response = (
                    general_chat(
                        user_question
                    )
                )
        st.success(
            response
        )