-- Players with under 30 rounds probably never reached either gate, so the
-- groups should look alike here. A gap would point to a problem with the split.
SELECT version, COUNT(*) AS players,
       SUM(retention_7::INT)::BIGINT AS retained_7, AVG(retention_7::INT) AS day_7
FROM players WHERE sum_gamerounds < 30 GROUP BY version ORDER BY version
