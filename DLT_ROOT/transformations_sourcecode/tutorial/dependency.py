# #create end to end basic pipeline


# from pyspark.sql.functions import *
# import dlt


# #staging area
# @dlt.table(
#     comment="staging_orders"
# )

# def staging_orders():
#     df = spark.readStream.table("dltbalaji.source.orders")
#     return df


# #create transform area

# @dlt.view(
#     name ="transform_orders"

# )

# def transform_orders():
#     df = spark.readStream.table("staging_orders")
#     df = df.withColumn("order_status",upper(col("order_status")))
#     return df


# #create aggregated arra

# @dlt.table(
#     name ="orders_agg",
#     comment="orders_agg"
# )

# def orders_agg():
#     df = spark.readStream.table("transform_orders")
#     df = df.groupBy("order_status").count()
#     return df