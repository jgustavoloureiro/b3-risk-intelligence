# Databricks notebook source
# MAGIC %md
# MAGIC # B3 Risk Intelligence - KRI Pipeline (demo)
# MAGIC **Dados sintéticos.** Notebook demonstrativo em formato Databricks source.

# COMMAND ----------
from pyspark.sql import functions as F, Window

base = "/Volumes/risk_demo/raw"
kri = (spark.read.option("header",True).option("inferSchema",True).csv(f"{base}/kri_timeseries.csv"))

# COMMAND ----------
# Silver: schema/rules + classification
silver=(kri
 .withColumn("value",F.col("value").cast("double"))
 .withColumn("green_threshold",F.col("green_threshold").cast("double"))
 .withColumn("amber_threshold",F.col("amber_threshold").cast("double"))
 .withColumn("status_calc",F.when((F.col("direction")=="max")&(F.col("value")<=F.col("green_threshold")),"Verde")
   .when((F.col("direction")=="max")&(F.col("value")<=F.col("amber_threshold")),"Âmbar")
   .when((F.col("direction")=="min")&(F.col("value")>=F.col("green_threshold")),"Verde")
   .when((F.col("direction")=="min")&(F.col("value")>=F.col("amber_threshold")),"Âmbar")
   .otherwise("Vermelho")))

# Example Delta write in a configured workspace:
# silver.write.format("delta").mode("overwrite").saveAsTable("risk_demo.silver.kri_timeseries")

# COMMAND ----------
# Gold: current KRI snapshot + trend
w=Window.partitionBy("kri_id").orderBy("period")
gold=(silver
 .withColumn("previous_value",F.lag("value").over(w))
 .withColumn("delta",F.col("value")-F.col("previous_value"))
 .withColumn("rn",F.row_number().over(Window.partitionBy("kri_id").orderBy(F.col("period").desc())))
 .filter("rn=1").drop("rn"))
display(gold.orderBy(F.desc("status_calc")))

# COMMAND ----------
# Early-warning example: rolling baseline and z-score
w6=Window.partitionBy("kri_id").orderBy("period").rowsBetween(-5,0)
ew=(silver
 .withColumn("rolling_mean",F.avg("value").over(w6))
 .withColumn("rolling_std",F.stddev("value").over(w6))
 .withColumn("z_score",(F.col("value")-F.col("rolling_mean"))/F.col("rolling_std"))
 .withColumn("early_warning",F.abs("z_score")>=F.lit(1.5)))
display(ew.filter("early_warning=true"))
