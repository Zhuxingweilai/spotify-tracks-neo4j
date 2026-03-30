# spotify-tracks-neo4j

Spotify-style CSV → cleaned table → Neo4j `LOAD CSV` files; imports up to **20,000** tracks with `PERFORMED_BY`, `BELONGS_TO`, `HAS_GENRE`. Homework demo, not a library.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Set `NEO4J_PASSWORD` in `.env` (never commit it).

## Run

```bash
python scripts/clean_spotify_dataset.py
python scripts/export_graph_csvs.py
```

Copy everything under `data/graph_csv/` into your Neo4j **`import/`** folder, then run in order: `cypher/01_constraints.cypher`, `02_load_tracks.cypher`, `03_load_relationships.cypher`. If CSVs live in a subfolder of `import/`, update the `file:///...` paths in `02` and `03`.

Extra relationship rows with no matching track are skipped (only 20k tracks are loaded).

**Model:** `(Track)-[:PERFORMED_BY]->(Artist)`, `(Track)-[:BELONGS_TO]->(Album)`, `(Track)-[:HAS_GENRE]->(Genre)`. Uniqueness: `Track.track_id`, `Artist|Album|Genre.name`.

**Benchmark:** `python scripts/benchmark_cypher_runs.py` (optional: `--query-file cypher/queries/task07_top_genres_by_track_count.cypher`).

Sample Cypher + timing averages: [`docs/assignment_queries.md`](docs/assignment_queries.md).

**Stack:** Python 3.10+, Neo4j 5.x, pandas, Bolt driver.
