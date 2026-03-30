"""Drop incomplete rows from the raw Spotify-style export and write a cleaned CSV."""

from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent

CRITICAL_COLS = [
    "track_id",
    "track_name",
    "artists",
    "album_name",
    "track_genre",
    "popularity",
    "danceability",
    "energy",
    "acousticness",
    "valence",
    "tempo",
]


def main() -> None:
    raw_path = REPO_ROOT / "data" / "raw" / "spotify_tracks.csv"
    out_path = REPO_ROOT / "data" / "processed" / "spotify_tracks_cleaned.csv"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(raw_path, index_col=0, low_memory=False)
    before = len(df)
    df = df.dropna(subset=CRITICAL_COLS)
    df.to_csv(out_path, index=False)
    print(f"Rows: {before} -> {len(df)} (written {out_path.relative_to(REPO_ROOT)})")


if __name__ == "__main__":
    main()
