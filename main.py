from extract import df_categoryname, df_products, df_order_payments, df_sellers
from load import criar_engine, criar_tabelas, ler_arquivo, inserir_dados, ler_arquivo_v2
from pathlib import Path
import psycopg

if __name__ == "__main__":
    engine = criar_engine()
    comando_sql = ler_arquivo_v2(Path("./sql/00_criar_raw.sql"))
    criar_tabelas(engine=engine, comando=comando_sql)
    inserir_dados(engine,"category_name",df_categoryname)
    inserir_dados(engine,"sellers",df_sellers)
    inserir_dados(engine, "products", df_products)
    inserir_dados(engine, "order_payments",df_order_payments)