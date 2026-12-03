-- 3. BATCH JOBS: each Wrapped "story" is its own query

-- top song
SELECT song, artist, count(*) AS plays
FROM plays GROUP BY song, artist ORDER BY plays DESC LIMIT 1;

-- top artist
SELECT artist, round(sum(minutes)) AS minutes
FROM plays GROUP BY artist ORDER BY minutes DESC LIMIT 1;

-- total minutes
SELECT round(sum(minutes)) AS minutes FROM plays;

-- your biggest month
SELECT strftime(played_at, '%B') AS month, count(*) AS plays
FROM plays GROUP BY month ORDER BY plays DESC LIMIT 1;
