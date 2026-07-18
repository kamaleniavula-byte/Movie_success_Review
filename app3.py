import streamlit as st
import requests
from openai import OpenAI

# -------------------------
# Configuration
# -------------------------
st.set_page_config(
    page_title="AI Movie Analyzer",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI Movie Success Analyzer")

# Sidebar
openai_key = st.sidebar.text_input("OpenAI API Key", type="password")
tmdb_key = st.sidebar.text_input("TMDb API Key", type="password")

movie_name = st.text_input("Enter Movie Name")

if st.button("Search Movie"):

    if not tmdb_key:
        st.error("Please enter your TMDb API Key")
        st.stop()

    url = f"https://api.themoviedb.org/3/search/movie?api_key={tmdb_key}&query={movie_name}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        if data["results"]:

            movie = data["results"][0]

            poster = movie["poster_path"]

            poster_url = "https://image.tmdb.org/t/p/w500" + poster

            col1, col2 = st.columns([1,2])

            with col1:
                st.image(poster_url, use_container_width=True)

            with col2:
                st.subheader(movie["title"])

                st.write("⭐ Rating:", movie["vote_average"])
                st.write("📅 Release:", movie["release_date"])
                st.write("🌍 Language:", movie["original_language"])

                st.write("Overview")
                st.write(movie["overview"])

            if openai_key:

                client = OpenAI(api_key=openai_key)

                prompt = f"""
Analyze this movie.

Title: {movie['title']}

Overview:
{movie['overview']}

Rating:
{movie['vote_average']}

Release Date:
{movie['release_date']}

Tell me:

1. Success Category
2. Strengths
3. Weaknesses
4. Marketing Strategy
5. Audience
6. Final Verdict
"""

                answer = client.responses.create(
                    model="gpt-5-mini",
                    input=prompt
                )

                st.subheader("🤖 AI Analysis")

                st.write(answer.output_text)

        else:
            st.warning("Movie not found.")

    else:
        st.error("Unable to connect to TMDb.")