# Sample Cypher and timings (Part 4)

Author: Xiaoya Lin. Import capped at 20k tracks (`cypher/02_load_tracks.cypher`). Averages are over 10 runs (s); first run often slower (warm cache).

## 1. Popular tracks (`popularity > 80`, top 20)

```cypher
MATCH (t:Track)
WHERE t.popularity > 80
RETURN t.track_name AS track_name, t.popularity AS popularity
ORDER BY popularity DESC
LIMIT 20
```

**Avg:** 0.2155

## 2. Title contains "love" or "dream" (top 50)

```cypher
MATCH (t:Track)
WHERE toLower(t.track_name) CONTAINS "love" OR toLower(t.track_name) CONTAINS "dream"
RETURN t.track_name AS track_name, t.popularity AS popularity
ORDER BY popularity DESC
LIMIT 50
```

**Avg:** 0.2329

## 3. Tracks by artist (example: Jason Mraz)

```cypher
MATCH (t:Track)-[:PERFORMED_BY]->(a:Artist)
WHERE a.name = "Jason Mraz"
RETURN t.track_name AS track_name, t.popularity AS popularity
ORDER BY popularity DESC
```

**Avg:** 0.2406

## 4. Danceable + high valence + popular

```cypher
MATCH (t:Track)
WHERE t.danceability > 0.7 AND t.valence > 0.7 AND t.popularity > 60
RETURN t.track_name AS track_name, t.popularity AS popularity, t.danceability AS danceability, t.valence AS valence
ORDER BY popularity DESC
LIMIT 50
```

**Avg:** 0.2349

## 5. Rename artist (example)

Use `:Artist`, not `: Artist`.

```cypher
MATCH (a:Artist)
WHERE a.name = "Jason Mraz"
SET a.name = "Jason M."
RETURN a
```

**Avg:** 0.2347

## 6. Avg popularity by genre

```cypher
MATCH (t:Track)-[:HAS_GENRE]->(g:Genre)
RETURN g.name AS genre_name, AVG(t.popularity) AS avg_popularity
ORDER BY avg_popularity DESC
```

**Avg:** 0.2328

## 7. Top genres by track count

```cypher
MATCH (t:Track)-[:HAS_GENRE]->(g:Genre)
RETURN g.name AS genre_name, COUNT(t) AS track_count
ORDER BY track_count DESC
LIMIT 10
```

**Avg:** 0.2205
