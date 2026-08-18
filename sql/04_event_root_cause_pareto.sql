-- Pareto de causas-raiz de eventos de risco
WITH base AS (
  SELECT root_cause, COUNT(*) AS events, SUM(estimated_loss_kbrl) AS loss_kbrl
  FROM silver.risk_events
  GROUP BY root_cause
), ranked AS (
  SELECT *, SUM(events) OVER() AS total_events
  FROM base
)
SELECT root_cause, events, loss_kbrl,
       events * 1.0 / total_events AS event_share,
       SUM(events) OVER(ORDER BY events DESC ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) * 1.0 / total_events AS cumulative_share
FROM ranked
ORDER BY events DESC;
