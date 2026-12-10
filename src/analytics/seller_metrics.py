def get_total_sellers(df):
    return len(df)


def get_total_sales(df):
    return df["total_sales"].sum()


def get_avg_seller_sales(df):
    return df["total_sales"].mean()


def get_avg_review_score(df):
    return df["avg_review_score"].mean()