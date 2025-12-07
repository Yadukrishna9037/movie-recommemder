import streamlit as st
import pickle
import pandas as pd
import requests


# --- PART 1: OPTIMIZED DATA LOADING (The Speed Fix) ---
# @st.cache_resource tells Streamlit to load this ONLY ONCE.
@st.cache_resource
def load_data():
    # Load the movie dictionary
    movie_dict = pickle.load(open('movie_dict.pkl', 'rb'))
    movies = pd.DataFrame(movie_dict)

    # Load the large similarity matrix
    similarity = pickle.load(open('similarity.pkl', 'rb'))
    return movies, similarity


# Load data immediately
movies, similarity = load_data()


# --- PART 2: API FUNCTION ---
def fetch_poster(movie_id):
    # REPLACE 'YOUR_API_KEY_HERE' WITH YOUR ACTUAL KEY
    url = "https://api.themoviedb.org/3/movie/{}?api_key=cab40fa1c51f280c7fe0dda31b5b98d6&language=en-US".format(movie_id)

    try:
        data = requests.get(url)
        data = data.json()
        poster_path = data['poster_path']
        full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
        return full_path
    except:
        # Fallback image if API fails
        return "https://via.placeholder.com/500x750?text=No+Image"


# --- PART 3: RECOMMENDATION LOGIC ---
def recommend(movie):
    # Find the index of the movie in the dataframe
    movie_index = movies[movies['title'] == movie].index[0]

    # Get similarity scores for this movie
    distances = similarity[movie_index]

    # Sort the movies based on similarity scores (highest first)
    # We skip the first one [1:6] because it is the movie itself
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    # Fetch details for the top 5 movies
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id

        # Add title
        recommended_movies.append(movies.iloc[i[0]].title)

        # Add poster
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters


# --- PART 4: THE USER INTERFACE ---
st.title('Movie Recommender System')

selected_movie_name = st.selectbox(
    'Type or select a movie from the dropdown',
    movies['title'].values
)

if st.button('Show Recommendation'):
    # Spinner gives visual feedback while fetching images
    with st.spinner('Finding best matches...'):
        names, posters = recommend(selected_movie_name)

        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            st.text(names[0])
            st.image(posters[0])
        with col2:
            st.text(names[1])
            st.image(posters[1])
        with col3:
            st.text(names[2])
            st.image(posters[2])
        with col4:
            st.text(names[3])
            st.image(posters[3])
        with col5:
            st.text(names[4])
            st.image(posters[4])