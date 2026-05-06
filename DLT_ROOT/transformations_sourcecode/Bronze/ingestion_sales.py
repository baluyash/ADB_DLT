import dlt


rules={
    "rule1": "sales_id IS NOT NULL"
    
}
#creat emepty streaming table

dlt.create_streaming_table(
    name ='sales_stg',
    expect_all_or_drop=rules
)

#create east sales flow
@dlt.append_flow(target ='sales_stg')
def east_sales():
    df = spark.readStream.table("dltbalaji.source.sales_east")
    return df

#create west sales flow
@dlt.append_flow(target ='sales_stg')
def west_sales():
    df = spark.readStream.table("dltbalaji.source.sales_west")
    return df