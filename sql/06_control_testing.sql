-- Efetividade de controles por domínio
SELECT domain, COUNT(*) AS controls, AVG(design_score) AS avg_design, AVG(operating_score) AS avg_operating,
       AVG(effectiveness) AS avg_effectiveness,
       SUM(CASE WHEN result <> 'Efetivo' THEN 1 ELSE 0 END) AS controls_to_review
FROM silver.controls
GROUP BY domain
ORDER BY avg_effectiveness;
