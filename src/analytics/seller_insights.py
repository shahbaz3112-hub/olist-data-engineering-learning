def generate_seller_insight(df):

    top_seller = df.loc[
        df["total_sales"].idxmax()
    ]

    return (
        f"Top seller generated "
        f"${top_seller['total_sales']:,.2f} "
        f"in revenue across "
        f"{top_seller['total_orders']} orders."
    )