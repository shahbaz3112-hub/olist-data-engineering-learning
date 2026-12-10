def is_review_question(
        question
):

    keywords = [

        "review",
        "rating",
        "customer",
        "complaint",
        "feedback",
        "negative",
        "positive",
        "delivery",
        "seller",
        "product"
    ]

    question = question.lower()

    return any(
        word in question
        for word in keywords
    )