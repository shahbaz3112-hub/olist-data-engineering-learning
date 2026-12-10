def get_total_reviews(df):
    return len(df)


def get_avg_review_score(df):
    return df["review_score"].mean()


def get_positive_reviews(df):

    return len(
        df[df["review_score"] >= 4]
    )


def get_negative_reviews(df):

    return len(
        df[df["review_score"] <= 2]
    )