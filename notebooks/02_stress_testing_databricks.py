# Databricks notebook source
# MAGIC %md
# MAGIC # Stress testing e priorização de risco
# MAGIC Quantificação demonstrativa com dados sintéticos.

# COMMAND ----------
from pyspark.sql import functions as F
scenarios=spark.read.option("header",True).option("inferSchema",True).csv("/Volumes/risk_demo/raw/stress_scenarios.csv")
scored=(scenarios
 .withColumn("residual_pressure",F.col("inherent_score")*(1-F.col("control_strength")/100.0))
 .withColumn("priority_index",F.col("residual_pressure")*F.col("simulated_impact_mbrl")))
display(scored.orderBy(F.desc("priority_index")))
