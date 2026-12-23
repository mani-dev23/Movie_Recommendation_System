import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


# Load datasets
movies = pd.read_csv("dataset/movies.csv")
ratings = pd.read_csv("dataset/ratings.csv")

# Remove missing and duplicate records
movies = movies.dropna().drop_duplicates()
ratings = ratings.dropna().drop_duplicates()

# Select top 500 users and top 1000 movies
top_users = ratings["userId"].value_counts().head(500).index
top_movies = ratings["movieId"].value_counts().head(1000).index

small_ratings = ratings[
    ratings["userId"].isin(top_users) &
    ratings["movieId"].isin(top_movies)
].copy()


user_movie_matrix = small_ratings.pivot(
    index="userId",
    columns="movieId",
    values="rating"
)

user_movie_filled = user_movie_matrix.fillna(0)

user_similarity = cosine_similarity(user_movie_filled)

user_similarity_df = pd.DataFrame(
    user_similarity,
    index=user_movie_filled.index,
    columns=user_movie_filled.index
)

movie_user_matrix = small_ratings.pivot(
    index="movieId",
    columns="userId",
    values="rating"
)

movie_user_filled = movie_user_matrix.fillna(0)

movie_similarity = cosine_similarity(movie_user_filled)

movie_similarity_df = pd.DataFrame(
    movie_similarity,
    index=movie_user_filled.index,
    columns=movie_user_filled.index
)


def user_user_recommend(user_id):

    if user_id not in user_movie_matrix.index:
        return []

    user_ratings = user_movie_matrix.loc[user_id]

    watched_movies = user_ratings.dropna().index

    similar_users = (
        user_similarity_df[user_id]
        .drop(user_id)
        .sort_values(ascending=False)
        .head(5)
    )

    recommendations = {}

    for similar_user, similarity in similar_users.items():

        ratings = user_movie_matrix.loc[similar_user]

        for movie_id, rating in ratings.dropna().items():

            if movie_id not in watched_movies:

                if movie_id not in recommendations:
                    recommendations[movie_id] = []

                recommendations[movie_id].append(
                    (rating, similarity)
                )

    scores = {}

    for movie_id, values in recommendations.items():

        total = sum(r * s for r, s in values)
        similarity_total = sum(s for r, s in values)

        if similarity_total > 0:
            scores[movie_id] = total / similarity_total

    return sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )[:5]



def item_item_recommend(user_id):

    if user_id not in movie_user_matrix.columns:
        return []

    user_ratings = movie_user_matrix[user_id]

    watched_movies = user_ratings.dropna()

    recommendations = {}

    for movie_id, rating in watched_movies.items():

        similar_movies = movie_similarity_df[movie_id]

        for similar_movie_id, similarity in similar_movies.items():

            if (
                similar_movie_id not in watched_movies.index
                and similarity > 0
            ):

                if similar_movie_id not in recommendations:
                    recommendations[similar_movie_id] = []

                recommendations[similar_movie_id].append(
                    (rating, similarity)
                )

    scores = {}

    for movie_id, values in recommendations.items():

        weighted_sum = sum(r * s for r, s in values)
        similarity_total = sum(s for r, s in values)

        if similarity_total > 0:
            scores[movie_id] = weighted_sum / similarity_total

    return sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )[:5]



def hybrid_recommend(user_id):

    user_recs = user_user_recommend(user_id)
    item_recs = item_item_recommend(user_id)

    combined_scores = {}

    for movie_id, score in user_recs:
        combined_scores.setdefault(movie_id, []).append(score)

    for movie_id, score in item_recs:
        combined_scores.setdefault(movie_id, []).append(score)

    final_scores = {}

    for movie_id, scores in combined_scores.items():
        final_scores[movie_id] = sum(scores) / len(scores)

    return sorted(
        final_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )[:5]