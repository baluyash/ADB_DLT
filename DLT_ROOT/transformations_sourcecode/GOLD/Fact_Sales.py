import dlt



#create empty streaming table

dlt.create_streaming_table(
    name ='Fact_sales'
)

#autocdc flow

dlt.create_auto_cdc_flow(
     target = "Fact_sales",
  source = "sales_enr_view",
  keys = ["sales_id"],
  sequence_by = "sale_timestamp",
  ignore_null_updates = False,
  apply_as_deletes = None,
  apply_as_truncates = None,
  column_list = None,
  except_column_list = None,
  stored_as_scd_type = 1,
  track_history_column_list = None,
  track_history_except_column_list = None
)
