"""
Spark Structured Streaming - Reads from Kafka topic, parses JSON messages,
and writes the streaming data to both the console and CSV files.
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

spark = SparkSession.builder \
    .appName("CryptoStreaming") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

schema = StructType([
    StructField("timestamp", StringType(), True),
    StructField("price", DoubleType(), True)
])

# Read from Kafka
raw_df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "crypto_prices") \
    .load()

# Convert bytes to string
json_df = raw_df.selectExpr("CAST(value AS STRING)")

# Parse JSON
parsed_df = json_df.select(
    from_json(col("value"), schema).alias("data")
).select("data.*")

# Convert timestamp
parsed_df = parsed_df.withColumn(
    "timestamp",
    to_timestamp(col("timestamp"))
)

# Calculate Moving Averages
windowed_df = parsed_df \
    .withWatermark("timestamp", "1 minute")

# Write stream to console
console_query = windowed_df.writeStream \
    .outputMode("append") \
    .format("console") \
    .start()

# Write stream to CSV
csv_query = windowed_df.writeStream \
    .outputMode("append") \
    .format("csv") \
    .option("path", "data/crypto_prices") \
    .option("checkpointLocation", "checkpoints/") \
    .start()

console_query.awaitTermination()
csv_query.awaitTermination()
