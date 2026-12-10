def get_total_customers(df):
    return len(df)


def get_total_revenue(df):
    return df["total_spent"].sum()


def get_avg_customer_value(df):
    return df["total_spent"].mean()


def get_avg_review_score(df):
    return df["avg_review_score"].mean()