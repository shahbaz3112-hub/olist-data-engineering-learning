def generate_review_insight(df):

    avg_score = df[
        "review_score"
    ].mean()

    total_reviews = len(df)

    return (
        f"Average review score is "
        f"{avg_score:.2f} across "
        f"{total_reviews:,} reviews."
    )