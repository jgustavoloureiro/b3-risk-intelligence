-- Databricks SQL / ANSI-friendly demonstrative transformation
CREATE OR REPLACE VIEW gold.vw_kri_current AS
WITH ranked AS (
  SELECT
    k.*,
    ROW_NUMBER() OVER (PARTITION BY kri_id ORDER BY period DESC) AS rn,
    LAG(value) OVER (PARTITION BY kri_id ORDER BY period) AS previous_value
  FROM silver.kri_timeseries k
)
SELECT
  period, kri_id, kri_name, domain, owner, unit, value,
  green_threshold, amber_threshold, direction, weight,
  CASE
    WHEN direction='max' AND value <= green_threshold THEN 'Verde'
    WHEN direction='max' AND value <= amber_threshold THEN 'Âmbar'
    WHEN direction='min' AND value >= green_threshold THEN 'Verde'
    WHEN direction='min' AND value >= amber_threshold THEN 'Âmbar'
    ELSE 'Vermelho'
  END AS status,
  value - previous_value AS delta
FROM ranked
WHERE rn=1;
