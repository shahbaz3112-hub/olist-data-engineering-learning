def build_review_prompt(
    reviews,
    question
):

    review_text = "\n".join(
        reviews
    )

    prompt = f"""
    You are an e-commerce
    business analyst.

    Review Data:

    {review_text}

    User Question:

    {question}

    Provide business insights
    and supporting evidence.
    """

    return prompt