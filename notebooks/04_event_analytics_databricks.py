# Databricks notebook source
# MAGIC %md
# MAGIC ## Event Analytics / Causa-raiz

# COMMAND ----------
from pyspark.sql import functions as F

events=(spark.table("silver.risk_events")
  .withColumn("is_critical", F.col("severity")==F.lit("Crítica")))

pareto=(events.groupBy("root_cause")
  .agg(F.count("*").alias("events"),F.sum("estimated_loss_kbrl").alias("loss_kbrl"))
  .orderBy(F.desc("events")))

pareto.write.format("delta").mode("overwrite").saveAsTable("gold.risk_event_root_cause")
