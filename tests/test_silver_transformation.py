from pyspark.sql import SparkSession
from pyspark.sql.functions import col


def test_customer_deduplication():

    spark = (
        SparkSession.builder
        .master("local[1]")
        .appName("CustomerTesting")
        .getOrCreate()
    )

    data = [
        (101, "Rahul", "rahul@gmail.com"),
        (102, "Priya", "priya@gmail.com"),
        (101, "Rahul", "rahul@gmail.com")
    ]

    columns = ["customer_id", "customer_name", "email"]

    df = spark.createDataFrame(data, columns)

    result = df.dropDuplicates(["customer_id"])

    assert result.count() == 2

    spark.stop()
