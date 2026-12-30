"""Find similar songs using six audio features and genre."""
import argparse
import csv
import math

FEATURES = ("danceability", "loudness", "acousticness", "instrumentalness", "valence", "energy")


def load_songs(path):
    songs = []
    seen = set()
    with open(path, encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            data = {key.lower().strip(): (value or "").strip() for key, value in row.items() if key}
            name = (data["track_name"], data["artist_name"], data["genre"])
            if not all(name):
                continue
            try:
                audio = tuple(float(data[key]) for key in FEATURES)
            except ValueError:
                continue
            song = (name, audio)
            if all(map(math.isfinite, audio)) and song not in seen:
                songs.append(song)
                seen.add(song)
    return songs


def make_vectors(songs):
    genres = sorted({name[2] for name, audio in songs})
    columns = list(zip(*(audio for name, audio in songs)))
    bounds = [(min(c), max(c)) for c in columns]
    scale = any(lo < 0 or hi > 1 for lo, hi in bounds)
    vectors = []
    for name, audio in songs:
        values = list(audio)
        if scale:
            values = [(v-lo)/(hi-lo) if hi > lo else 0 for v, (lo, hi) in zip(audio, bounds)]
        values.extend(int(name[2] == genre) for genre in genres)
        length = math.sqrt(sum(v*v for v in values))
        vectors.append([v / (length or 1) for v in values])
    return vectors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    parser.add_argument("title")
    parser.add_argument("artist")
    args = parser.parse_args()
    songs = load_songs(args.csv_file)
    query = (args.title.strip().casefold(), args.artist.strip().casefold())
    selected = next((i for i, (name, _) in enumerate(songs)
                     if (name[0].casefold(), name[1].casefold()) == query), None)
    if selected is None:
        parser.error("Song not found. Check the title and artist.")
    vectors = make_vectors(songs)
    # The dot product of two unit vectors equals their cosine similarity.
    scores = []
    for i, vector in enumerate(vectors):
        if i != selected:
            score = sum(a*b for a, b in zip(vectors[selected], vector))
            scores.append((score, i))
    scores.sort(key=lambda pair: pair[0], reverse=True)
    for score, i in scores[:5]:
        title, artist, genre = songs[i][0]
        print(f"{title} — {artist} | {genre} | {score:.4f}")


if __name__ == "__main__":
    main()
