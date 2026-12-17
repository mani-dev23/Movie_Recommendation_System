# 🎬 Movie Recommendation System

## 📌 Project Overview

The Movie Recommendation System is a Machine Learning project that uses **Collaborative Filtering** techniques to recommend movies based on users' rating preferences.

The system takes a User ID as input and recommends the **Top 5 movies** that the user may enjoy based on the preferences of similar users.

This project implements two collaborative filtering approaches:
- User-User Collaborative Filtering
- Item-Item Collaborative Filtering

## 🎯 Project Objectives

- Understand and implement Collaborative Filtering.
- Analyze user-movie rating patterns.
- Identify users with similar movie preferences.
- Calculate movie similarities.
- Generate personalized Top 5 movie recommendations.
- Handle missing values and preprocess the dataset.

## 📂 Dataset

This project uses the **MovieLens Dataset** provided by GroupLens Research.

Dataset download:
https://grouplens.org/datasets/movielens/

The dataset contains:
- `ratings.csv` – User ratings for movies.
- `movies.csv` – Movie titles and genres.

### Dataset Setup

1. Download a suitable MovieLens dataset from GroupLens.
2. Extract the downloaded ZIP file.
3. Place `ratings.csv` and `movies.csv` inside the `dataset/` folder.

**Note:** Dataset CSV files are excluded from this GitHub repository because of their large file sizes.

## ⚙️ Project Workflow

1. **Data Collection** – Download the MovieLens dataset.
2. **Data Preprocessing** – Load data, inspect missing values, remove duplicates if necessary, and prepare the data.
3. **Exploratory Data Analysis (EDA)** – Understand user ratings and movie preferences.
4. **User-User Collaborative Filtering** – Find users with similar rating patterns and recommend movies.
5. **Item-Item Collaborative Filtering** – Identify movies with similar rating patterns and recommend movies.
6. **Recommendation Generation** – Generate the Top 5 movie recommendations for a given User ID.
7. **Evaluation** – Compare recommendation approaches using suitable evaluation metrics.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Git & GitHub

## 📁 Project Structure

```text
Movie_Recommendation_System/
│
├── dataset/
│   ├── movies.csv
│   └── ratings.csv
│
├── notebooks/
│   └── day1.ipynb
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 🚀 Project Status

**Currently in Development**

This project is being developed step by step, starting with dataset exploration and preprocessing, followed by collaborative filtering implementation.

## 👨‍💻 Author

**Manikandan R**

B.Tech – Information Technology