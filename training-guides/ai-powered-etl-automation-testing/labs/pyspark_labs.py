"""PySpark validation examples for Module 4. Runs in local mode."""

from __future__ import annotations

from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

DATA = Path(__file__).resolve().parent / "data"


_SPARK: SparkSession | None = None


def spark_session() -> SparkSession:
    global _SPARK
    if _SPARK is None:
        _SPARK = (
            SparkSession.builder.master("local[1]")
            .appName("etl-training-lab")
            .config("spark.ui.enabled", "false")
            .config("spark.sql.shuffle.partitions", "2")
            .getOrCreate()
        )
        _SPARK.sparkContext.setLogLevel("ERROR")
    return _SPARK


def stop_spark() -> None:
    global _SPARK
    if _SPARK is not None:
        _SPARK.stop()
        _SPARK = None


def duplicate_current_customers() -> list[str]:
    spark = spark_session()
    target = spark.read.option("header", True).csv(str(DATA / "target_dim_customer.csv"))
    dupes = (
        target.filter(F.col("is_current") == "Y")
        .groupBy("customer_id")
        .count()
        .filter(F.col("count") > 1)
        .select("customer_id")
        .collect()
    )
    return sorted(row["customer_id"] for row in dupes)


def missing_customers() -> list[str]:
    spark = spark_session()
    source = spark.read.option("header", True).csv(str(DATA / "source_customer.csv"))
    target = spark.read.option("header", True).csv(str(DATA / "target_dim_customer.csv"))
    current = target.filter(F.col("is_current") == "Y").select("customer_id").dropDuplicates()
    missing = source.join(current, on="customer_id", how="left_anti").select("customer_id").collect()
    return sorted(row["customer_id"] for row in missing)
