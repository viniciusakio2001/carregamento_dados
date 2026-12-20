import pandas as pd

caminho = r"W:\Estudos\dbt\dados"
arquivos = [
    "olist_customers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_reviews_dataset.csv",
]

for nome in arquivos:
    df = pd.read_csv(f"{caminho}\\{nome}", dtype=str, keep_default_na=False)
    print(nome, len(df))