from pyspark.sql import SparkSession
from pyspark.sql.functions import sum

spark = SparkSession.builder \
    .appName("Olist Pipeline") \
    .getOrCreate()

orders_path = "data/olist_orders_dataset.csv"
items_path = "data/olist_order_items_dataset.csv"
products_path = "data/olist_products_dataset.csv"

orders = spark.read.csv(orders_path, header=True, inferSchema=True)
items = spark.read.csv(items_path, header=True, inferSchema=True)
products = spark.read.csv(products_path, header=True, inferSchema=True)

df = items.join(products, "product_id")

df_grouped = df.groupBy("product_category_name") \
    .agg(sum("price").alias("total_vendas")) \
    .orderBy("total_vendas", ascending=False)

df_grouped.show(10)

df_grouped.toPandas().to_csv("output/resultado.csv", index=False)

print("Pipeline executado com sucesso 🚀")