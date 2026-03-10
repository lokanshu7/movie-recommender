import streamlit as st
from src.recommender import search, recommend, fetch_poster

st.set_page_config(page_title="Movie Recommender", layout="wide")

st.title("🎬 Movie Recommender System")

movie_input = st.text_input("Type a movie name")

if movie_input:
    results = search(movie_input)

    if results:
        selected_movie = st.selectbox("Select movie", results)

        if st.button("Recommend"):
            recommendations = recommend(selected_movie)

            st.subheader("Recommended Movies")

            cols = st.columns(5)

            for col, movie in zip(cols, recommendations):
                with col:
                    poster = fetch_poster(movie)
                    if poster:
                        st.image(poster)
                    st.caption(movie)
    else:
        st.warning("No movie found")
