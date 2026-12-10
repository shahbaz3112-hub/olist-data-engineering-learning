from pathlib import Path

PROJECT_ROOT = Path(
    r"C:\Users\shahb\OneDrive\My Projects\Olist Data Engineering\olist-data-engineering"
)

DATA_DIR = PROJECT_ROOT / "data" / "olist-curated-bucket"

FACT_SALES = DATA_DIR / "fact_sales"
DIM_CUSTOMER = DATA_DIR / "dim_customer"
DIM_PRODUCT = DATA_DIR / "dim_product"
DIM_SELLER = DATA_DIR / "dim_seller"
DIM_DATE = DATA_DIR / "dim_date"

CUSTOMER_360 = DATA_DIR / "customer_360"
SELLER_PERFORMANCE = DATA_DIR / "seller_performance"
CUSTOMER_REVIEWS = DATA_DIR / "customer_reviews_enriched"