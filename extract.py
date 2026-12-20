
import pandas as pd

caminho = "../dados"

df_order_payments = pd.read_csv(filepath_or_buffer=f"{caminho}/olist_order_payments_dataset.csv", sep=",")
df_products = pd.read_csv(filepath_or_buffer=f"{caminho}/olist_products_dataset.csv", sep=",")
df_sellers= pd.read_csv(filepath_or_buffer=f"{caminho}/olist_sellers_dataset.csv", sep=",")
df_categoryname = pd.read_csv(filepath_or_buffer=f"{caminho}/product_category_name_translation.csv", sep=",")

df_sellers = df_sellers.rename(columns={"seller_zip_code_prefix": "zip_code"})
df_products = df_products.rename(columns={
        "product_category_name": "category_name",
        "product_name_lenght": "name_length",
        "product_description_lenght": "description_length",
        "product_photos_qty": "photho_qty",
        "product_weight_g": "weight",
        "product_length_cm": "length_cm",
        "product_height_cm": "height_cm",
        "product_width_cm": "width_cm"
    })
df_categoryname = df_categoryname.rename(columns={
    "product_category_name": "category_name",
    "product_category_name_english": "category_name_english"
})


