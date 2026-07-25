SELECT
    player_of_match,
    COUNT(*) AS awards_count
FROM matches
WHERE player_of_match != 'Not Available'
GROUP BY player_of_match
ORDER BY awards_count DESC
LIMIT 10