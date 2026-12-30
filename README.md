# Music Recommendation System

A small content-based recommender for the CU6051NP Artificial Intelligence coursework proposal. Enter a song title and artist to find five similar tracks without using a listener's history.

## Run the example

Use Python 3.9 or later. No extra packages are required. Place a local copy of `tcc_ceds_music.csv` in this folder and run:

```sh
python3 recommend.py tcc_ceds_music.csv "I Believe" "Frankie Laine"
```

The CSV is excluded from this repository. If using the coursework export, replace the filename with `Music_Snowflake.csv`. Column names can be uppercase or lowercase.

## How it works

The script reads the track name, artist, genre and six audio features: danceability, loudness, acousticness, instrumentalness, valence and energy. It skips incomplete records and duplicates, scales the audio features if needed and adds one indicator for each genre.

It compares the selected track with every other track using cosine similarity. The five highest scores appear first, with ties resolved in file order. Each result shows the title, artist, genre and similarity score.

A score measures how closely the features match. Whether a listener enjoys the recommendations remains to be evaluated. The proposal covers Precision@5, catalogue coverage and intra-list diversity.

[System architecture](docs/architecture.png) · [Flowchart](docs/flowchart.png)
