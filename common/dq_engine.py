from pyspark.sql.functions import col

def run_order_dq(df):

    good_df = df.filter(
        col("order_id").isNotNull() &
        col("customer_id").isNotNull() &
        (col("amount") > 0) &
        col("status").isin("PLACED","SHIPPED","CANCELLED")
    )

    bad_df = df.subtract(good_df)

    return good_df, bad_df