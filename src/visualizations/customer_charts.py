import plotly.express as px

def create_top_customer_chart(df):

    top_df = df \
        .sort_values(
            "total_spent",
            ascending=False
        ) \
        .head(10)

    return px.bar(
        top_df,
        x="customer_id",
        y="total_spent"
    )

def top_customers_chart(df):

    top_df = (
        df.sort_values(
            "total_spent",
            ascending=False
        )
        .head(10)
    )

    fig = px.bar(
        top_df,
        x="customer_id",
        y="total_spent",
        title="Top 10 Customers by Revenue"
    )

    return fig

def revenue_by_state_chart(df):

    state_df = (
        df.groupby("customer_state")
        ["total_spent"]
        .sum()
        .reset_index()
        .sort_values(
            "total_spent",
            ascending=False
        )
    )

    fig = px.bar(
        state_df,
        x="customer_state",
        y="total_spent",
        title="Revenue by State"
    )

    return fig