# Movie Recommender System 🎬

A **Content-Based Movie Recommender System** built using **Python, NLP feature extraction, and cosine similarity**.
The system recommends movies similar to the one selected by the user based on metadata and text features.

## Features

* Content-based recommendation engine
* Cosine similarity based movie matching
* Interactive interface for selecting movies
* Fast recommendation generation

## Tech Stack

* Python
* Pandas
* Scikit-learn
* NLP (CountVectorizer)
* Cosine Similarity

## Project Structure

movie-recommender
│
├── app.py
├── movies.pkl
├── requirements.txt
├── README.md
└── data/

## Important Note

The file **`similarity.pkl`** is not included in this repository because it exceeds GitHub's 100MB file size limit.

## How to Generate similarity.pkl

Run the script or notebook that builds the similarity matrix:

```bash
python generate_similarity.py
```

This will create the required **similarity.pkl** file locally.

## How to Run the Project

1. Clone the repository

```bash
git clone https://github.com/lokanshu7/movie-recommender.git
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the application

```bash
python app.py
```