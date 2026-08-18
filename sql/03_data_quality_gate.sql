-- Data-quality gate: publish only datasets at/above the governance threshold
SELECT dataset,
       AVG(score) AS dq_score,
       MIN(score) AS worst_dimension,
       CASE WHEN MIN(score) >= 95 THEN 'PUBLISH'
            WHEN MIN(score) >= 92 THEN 'PUBLISH_WITH_WARNING'
            ELSE 'BLOCK' END AS release_decision
FROM silver.data_quality_results
GROUP BY dataset;
