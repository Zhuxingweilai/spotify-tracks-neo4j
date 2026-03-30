"""Run a Cypher statement repeatedly and print per-run and average wall time."""

import argparse
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from neo4j import GraphDatabase

REPO_ROOT = Path(__file__).resolve().parent.parent

DEFAULT_QUERY = """
MATCH (t:Track)-[:HAS_GENRE]->(g:Genre)
RETURN g.name AS genre_name, COUNT(t) AS track_count
ORDER BY track_count DESC
LIMIT 10
"""


def main() -> None:
    load_dotenv(REPO_ROOT / ".env")
    parser = argparse.ArgumentParser(description="Benchmark a Cypher query over Neo4j Bolt.")
    parser.add_argument(
        "--runs",
        type=int,
        default=10,
        help="Number of timed executions (default: 10)",
    )
    parser.add_argument(
        "--query-file",
        type=Path,
        default=None,
        help="Path to a .cypher file; defaults to built-in Task 7 style query",
    )
    args = parser.parse_args()

    uri = os.environ.get("NEO4J_URI", "bolt://localhost:7687")
    user = os.environ.get("NEO4J_USER", "neo4j")
    password = os.environ.get("NEO4J_PASSWORD")
    if not password:
        raise SystemExit(
            "NEO4J_PASSWORD is not set. Copy .env.example to .env and set credentials."
        )

    if args.query_file:
        query = args.query_file.read_text(encoding="utf-8")
    else:
        query = DEFAULT_QUERY

    driver = GraphDatabase.driver(uri, auth=(user, password))
    try:
        total = 0.0
        with driver.session() as session:
            for i in range(args.runs):
                start = time.perf_counter()
                session.run(query).consume()
                elapsed = time.perf_counter() - start
                total += elapsed
                print(f"Run {i + 1}: {elapsed:.6f} seconds")
        print(f"Average execution time (s): {total / args.runs}")
    finally:
        driver.close()


if __name__ == "__main__":
    main()
