import streamlit as st

from recommender import (
    hybrid_recommend,
    movies,
    user_movie_matrix
)

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# Header
st.title("🎬 Movie Recommendation System")

st.markdown(
    "### Discover your next favourite movie!"
)

st.write(
    "Powered by User-User and Item-Item Collaborative Filtering."
)

st.divider()

# Sidebar
st.sidebar.title("About Project")
st.sidebar.write(
    "This application recommends movies "
    "using a Hybrid Recommendation Algorithm."
)

st.sidebar.info(
    "Dataset: MovieLens Latest Small"
)

# User input
st.subheader("Find Your Movies")

user_id = st.number_input(
    "Enter your User ID",
    min_value=1,
    step=1
)

if st.button("🍿 Recommend Movies", type="primary"):

    if user_id not in user_movie_matrix.index:

        st.warning("Please enter a valid User ID.")

    else:

        recommendations = hybrid_recommend(user_id)

        st.divider()

        st.subheader("🎥 Your Top 5 Recommendations")

        if recommendations:

            for rank, (movie_id, score) in enumerate(
                recommendations, start=1
            ):

                title = movies.loc[
                    movies["movieId"] == movie_id, "title"
                ]

                if not title.empty:

                    with st.container(border=True):

                        st.markdown(
                            f"### {rank}. {title.iloc[0]}"
                        )

                        st.progress(
                            min(max(score / 5, 0.0), 1.0)
                        )

                        st.caption(
                            f"Recommendation Score: {score:.2f} / 5"
                        )

        else:

            st.info("No recommendations available.")