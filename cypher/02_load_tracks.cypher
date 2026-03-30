// Import at most 20_000 tracks (assignment note). Copy CSVs into Neo4j `import/` first.
// If files live in a subfolder, use e.g. file:///graph_csv/tracks.csv
LOAD CSV WITH HEADERS FROM 'file:///tracks.csv' AS row
WITH row
LIMIT 20000
MERGE (t:Track {track_id: row.track_id})
SET
  t.track_name = row.track_name,
  t.popularity = toInteger(row.popularity),
  t.danceability = toFloat(row.danceability),
  t.valence = toFloat(row.valence),
  t.acousticness = toFloat(row.acousticness);
