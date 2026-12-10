from src.ai.llm_client import (
    ask_llm
)


def analyze_reviews(
    review_df,
    user_question
):

    reviews = (
        review_df[
            "review_comment_message"
        ]
        .dropna()
        .head(10)
        .tolist()
    )

    review_text = "\n".join(
        reviews
    )

    prompt = f"""
    You are an e-commerce
    business analyst.

    Customer Reviews:

    {review_text}

    Question:

    {user_question}

    Generate a business-focused
    answer.
    """

    return ask_llm(
        prompt
    )