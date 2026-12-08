-- One row per player? Any missing values or extreme outliers?
SELECT COUNT(*) AS n_rows,
       COUNT(DISTINCT userid) AS players,
       COUNT(*) FILTER (WHERE version IS NULL OR retention_1 IS NULL OR retention_7 IS NULL) AS missing,
       COUNT(*) FILTER (WHERE sum_gamerounds = 0) AS never_played,
       MAX(sum_gamerounds) AS max_rounds,
       QUANTILE_CONT(sum_gamerounds, 0.999) AS p999_rounds
FROM players
