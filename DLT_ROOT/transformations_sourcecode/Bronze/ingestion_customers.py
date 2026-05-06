import dlt

rules={

    "rule1":"customer_id IS NOT NULL",
    "rule2":"customer_name IS NOT NULL"
}
#ingesting Customers
@dlt.table(
    name='customers_stg'
)
@dlt.expect_all(rules)
def customers_stg():
  df = spark.readStream.table("dltbalaji.source.customers")
  return df


