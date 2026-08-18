-- Breaches and governance prioritization
SELECT
  k.domain,
  COUNT(*) AS total_kris,
  SUM(CASE WHEN k.status <> 'Verde' THEN 1 ELSE 0 END) AS breaches,
  SUM(CASE WHEN k.status = 'Vermelho' THEN 1 ELSE 0 END) AS critical_breaches,
  SUM(CASE WHEN a.overdue AND a.criticality='Crítica' THEN 1 ELSE 0 END) AS critical_actions_overdue
FROM gold.vw_kri_current k
LEFT JOIN gold.mitigation_actions a ON a.domain=k.domain
GROUP BY k.domain
ORDER BY critical_breaches DESC, breaches DESC;
