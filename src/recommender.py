import pickle
import requests

links = pickle.load(open("data/links.pkl", "rb"))
API_KEY = "e7f55394f006fb5083696a00cca2956e"

movies = pickle.load(open("data/movies.pkl", "rb"))
cosine_sim = pickle.load(open("data/similarity.pkl", "rb"))
indices = pickle.load(open("data/indices.pkl", "rb"))

def recommend(title):
    idx = indices[title]

    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    sim_scores = sim_scores[1:6]
    movie_indices = [i[0] for i in sim_scores]

    return movies["title"].iloc[movie_indices].tolist()

def search(title):
    matches = movies[movies["title"].str.contains(title, case=False, na=False)]
    return matches["title"].head(10).tolist()

def fetch_poster(title):
    clean_title = title.rsplit("(",1)[0].strip()
    url = f"https://api.themoviedb.org/3/search/movie?api_key={"e7f55394f006fb5083696a00cca2956e"}&query={clean_title}"

    data = requests.get(url).json()

    try:
        poster_path = data["results"][0]["poster_path"]
        full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
    except:
        full_path = None

    return full_path
