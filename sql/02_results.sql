-- Metrics per group. Median and trimmed mean are shown because one player
-- logged 49,854 rounds, which distorts the plain mean.
SELECT version,
       COUNT(*) AS players,
       SUM(retention_1::INT)::BIGINT AS retained_1,
       SUM(retention_7::INT)::BIGINT AS retained_7,
       AVG(retention_1::INT) AS day_1,
       AVG(retention_7::INT) AS day_7,
       AVG(sum_gamerounds) AS mean_rounds,
       AVG(sum_gamerounds) FILTER (WHERE sum_gamerounds < 10000) AS mean_rounds_no_outlier,
       MEDIAN(sum_gamerounds) AS median_rounds
FROM players GROUP BY version ORDER BY version
