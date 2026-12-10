def generate_executive_summary(
        customer_df,
        seller_df,
        review_df
):

    total_customers = len(customer_df)

    total_revenue = customer_df[
        "total_spent"
    ].sum()

    total_sellers = len(seller_df)

    avg_review = review_df[
        "review_score"
    ].mean()

    summary = f"""
    Business Overview

    • Total Customers: {total_customers:,}

    • Total Revenue:
      ${total_revenue:,.2f}

    • Total Sellers:
      {total_sellers:,}

    • Average Review Score:
      {avg_review:.2f}

    Overall customer sentiment
    appears positive and revenue
    generation remains healthy.
    """

    return summary