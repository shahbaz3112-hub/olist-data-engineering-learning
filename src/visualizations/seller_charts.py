import plotly.express as px


def top_sellers_chart(df):

    top_df = (
        df.sort_values(
            "total_sales",
            ascending=False
        )
        .head(10)
    )

    fig = px.bar(
        top_df,
        x="seller_id",
        y="total_sales",
        title="Top 10 Sellers by Revenue"
    )

    return fig