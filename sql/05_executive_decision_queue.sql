-- Exemplo: fila executiva de decisões por risco, KRI e ação
SELECT risk_id AS item_id, 'RISK' AS item_type, domain, owner, residual_score AS score,
       CASE WHEN appetite_status='Fora' THEN 'ESCALAR' WHEN trend='Piorando' THEN 'MONITORAR' ELSE 'ROTINA' END AS decision_status
FROM gold.fact_risk_current
WHERE appetite_status='Fora' OR trend='Piorando'
ORDER BY score DESC;
