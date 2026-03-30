MATCH (t:Track)-[:HAS_GENRE]->(g:Genre)
RETURN g.name AS genre_name, COUNT(t) AS track_count
ORDER BY track_count DESC
LIMIT 10;
