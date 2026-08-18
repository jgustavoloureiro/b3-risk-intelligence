# Databricks notebook source
# MAGIC %md
# MAGIC ## Stress Testing probabilístico — case demonstrativo

# COMMAND ----------
import numpy as np
from pyspark.sql import functions as F

scenarios = spark.table("gold.dim_stress_scenario")

def simulate_loss(base_impact, likelihood, control_strength, n=10000, seed=42):
    rng=np.random.default_rng(seed)
    sigma=max(.18,.58-(control_strength/100)*.35)
    mu=np.log(max(base_impact,.1))-.5*sigma*sigma
    loss=rng.lognormal(mu,sigma,n)*(0.55+likelihood*.12)
    return float(loss.mean()), float(np.quantile(loss,.95)), float(np.quantile(loss,.99))

# Resultado esperado: Expected Loss, VaR95 e VaR99 por cenário, gravados em Gold.
