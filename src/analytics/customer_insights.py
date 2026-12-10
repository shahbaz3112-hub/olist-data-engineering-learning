def generate_customer_insights(df):

    top_customer = df.loc[
        df["total_spent"].idxmax()
    ]

    return (
        f"Highest value customer generated "
        f"${top_customer['total_spent']:.2f} "
        f"in revenue."
    )