"""Split the cleaned table into node and relationship CSVs for Neo4j LOAD CSV / Browser import."""

from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    src = REPO_ROOT / "data" / "processed" / "spotify_tracks_cleaned.csv"
    out_dir = REPO_ROOT / "data" / "graph_csv"
    out_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(src, low_memory=False)

    df_tracks = df[
        [
            "track_id",
            "track_name",
            "popularity",
            "danceability",
            "valence",
            "acousticness",
            "album_name",
            "track_genre",
            "artists",
        ]
    ].drop_duplicates(subset=["track_id"])

    df_tracks.to_csv(out_dir / "tracks.csv", index=False)

    df_tracks["artist_list"] = df_tracks["artists"].astype(str).str.split(";")
    unique_artists = {
        artist.strip()
        for sublist in df_tracks["artist_list"]
        for artist in sublist
    }
    pd.DataFrame(sorted(unique_artists), columns=["name"]).to_csv(
        out_dir / "artists.csv", index=False
    )

    df_albums = df_tracks[["album_name"]].drop_duplicates()
    df_albums.rename(columns={"album_name": "name"}, inplace=True)
    df_albums.to_csv(out_dir / "albums.csv", index=False)

    df_genres = df_tracks[["track_genre"]].drop_duplicates()
    df_genres.rename(columns={"track_genre": "name"}, inplace=True)
    df_genres.to_csv(out_dir / "genres.csv", index=False)

    rows: list[dict[str, str]] = []
    for _, row in df_tracks.iterrows():
        tid = row["track_id"]
        for artist in row["artist_list"]:
            rows.append({"track_id": tid, "artist_name": artist.strip()})
    pd.DataFrame(rows).to_csv(out_dir / "rel_performed_by.csv", index=False)

    df_tracks[["track_id", "album_name"]].drop_duplicates().to_csv(
        out_dir / "rel_belongs_to.csv", index=False
    )
    df_tracks[["track_id", "track_genre"]].drop_duplicates().to_csv(
        out_dir / "rel_has_genre.csv", index=False
    )

    print(f"Wrote graph CSVs under {out_dir.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
