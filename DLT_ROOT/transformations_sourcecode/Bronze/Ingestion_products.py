import dlt


rules={

    "rule1" : "product_id IS NOT NULL",
    "rule2" : "price > 0"
}
#ingesting products
@dlt.table(
    name='products_stg'
)

@dlt.expect_all_or_drop(rules)
def products_stg():
  df = spark.readStream.table("dltbalaji.source.products")
  return df


