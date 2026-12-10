from src.ai.llm_client import ask_llm

def review_analysis(
    review_df,
    question
    ):

    reviews = (
        review_df[
            "review_comment_message"
        ]
        .dropna()
        .head(20)
        .tolist()
    )

    review_text = "\n".join(
        reviews
    )

    prompt = f"""
    You are an ecommerce
    review analyst.

    Reviews:

    {review_text}

    Question:

    {question}

    Provide business insights.
    """

    return ask_llm(prompt)

def get_negative_reviews(df):

    return df[
        df["review_score"] <= 2
    ]
	
def get_positive_reviews(df):

    return df[
        df["review_score"] >= 4
    ]

def summarize_review_stats(df):

    total_reviews = len(df)

    negative_reviews = len(
        df[df["review_score"] <= 2]
    )

    positive_reviews = len(
        df[df["review_score"] >= 4]
    )

    return f"""
    Total Reviews: {total_reviews:,}

    Positive Reviews: {positive_reviews:,}

    Negative Reviews: {negative_reviews:,}
    """