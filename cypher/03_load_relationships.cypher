// Run after 02_load_tracks.cypher. Relationship files must be in the same import directory.

LOAD CSV WITH HEADERS FROM 'file:///rel_performed_by.csv' AS row
MATCH (t:Track {track_id: row.track_id})
MERGE (a:Artist {name: row.artist_name})
MERGE (t)-[:PERFORMED_BY]->(a);

LOAD CSV WITH HEADERS FROM 'file:///rel_belongs_to.csv' AS row
MATCH (t:Track {track_id: row.track_id})
MERGE (b:Album {name: row.album_name})
MERGE (t)-[:BELONGS_TO]->(b);

LOAD CSV WITH HEADERS FROM 'file:///rel_has_genre.csv' AS row
MATCH (t:Track {track_id: row.track_id})
MERGE (g:Genre {name: row.track_genre})
MERGE (t)-[:HAS_GENRE]->(g);
