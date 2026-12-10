import duckdb
from src.config import *

con = duckdb.connect()


def load_fact_sales():
    return con.sql(
        f"""
        SELECT *
        FROM read_parquet('{FACT_SALES}/*.parquet')
        """
    ).df()


def load_customer_360():
    return con.sql(
        f"""
        SELECT *
        FROM read_parquet('{CUSTOMER_360}/*.parquet')
        """
    ).df()


def load_seller_performance():
    return con.sql(
        f"""
        SELECT *
        FROM read_parquet('{SELLER_PERFORMANCE}/*.parquet')
        """
    ).df()


def load_reviews():
    return con.sql(
        f"""
        SELECT *
        FROM read_parquet('{CUSTOMER_REVIEWS}/*.parquet')
        """
    ).df()