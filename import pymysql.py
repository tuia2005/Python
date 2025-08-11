import pymysql
import pandas as pd

# Conectar ao banco de dados MySQL
def connect_db():
  try:
    return pymysql.connect(
        host='ip-45-79-142-173.cloudezapp.io',  # Host do banco de dados
        user='estudante',         # Nome do usuário do banco de dados
        password='estudante123', # Senha do usuário do banco de dados
        db='pratica_olist',       # Nome do seu banco de dados
        port=3306               # Porta padrão para MySQL
    )
  except Exception as e:
    print(f"Erro ao conectar ao banco de dados: {e}")
    
def fetch_data(tabela):
  conn = connect_db()
  if conn is not None:
    query = f"SELECT * FROM {tabela}" # interpolação de string
    df = pd.read_sql(query, conn)
    conn.close()
    return df
  else:
    print("Falha ao conectar ao banco de dados.")
    return pd.DataFrame()
  
import pandas as pd

orders = pd.read_csv('olist_orders_dataset.csv')
order_items = pd.read_csv('olist_order_items_dataset.csv')
order_payments = pd.read_csv('olist_order_payments_dataset.csv')
order_reviews = pd.read_csv('olist_order_reviews_dataset.csv')
customers = pd.read_csv('olist_order_customers_dataset.csv')
products = pd.read_csv('olist_products_dataset.csv')
sellers = pd.read_csv('olist_sellers_dataset.csv')
geolocation = pd.read_csv('olist_geolocation_dataset.csv')

merged = pd.merge(orders, order_items, on='order_id', how='inner')

merged = pd.merge(merged, order_payments, on='order_id', how='left')

merged = pd.merge(merged, order_reviews, on='order_id', how='left')

merged = pd.merge(merged, customers, on='customer_id', how='left')

merged = pd.merge(merged, products, on='product_id', how='left')

merged = pd.merge(merged, sellers, on='seller_id', how='left')

merged = pd.merge(merged, geolocation, left_on='customer_zip_code_prefix', right_on='zip_code_prefix', how='left', suffixes=('', '_geo_customer'))

merged = pd.merge(merged, geolocation, left_on='seller_zip_code_prefix', right_on='zip_code_prefix', how='left', suffixes=('', '_geo_seller'))

print(merged.head())

merged.to_csv('olist_dados_completos.csv', index=False)



