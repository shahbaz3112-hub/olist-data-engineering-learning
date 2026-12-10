import plotly.express as px


def review_score_distribution(df):

    score_df = (
        df.groupby("review_score")
          .size()
          .reset_index(name="count")
    )

    fig = px.bar(
        score_df,
        x="review_score",
        y="count",
        title="Review Score Distribution"
    )

    return fig

def category_rating_chart(df):

    category_df = (
        df.groupby(
            "product_category_name"
        )["review_score"]
        .mean()
        .reset_index()
        .sort_values(
            "review_score",
            ascending=False
        )
        .head(10)
    )

    fig = px.bar(
        category_df,
        x="product_category_name",
        y="review_score",
        title="Highest Rated Categories"
    )

    return fig