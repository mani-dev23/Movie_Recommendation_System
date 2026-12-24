# 🎬 Movie Recommendation System

A Movie Recommendation System built using **Python, Pandas, Scikit-learn, and Streamlit**. This project uses Collaborative Filtering techniques to recommend the Top 5 movies based on a user's previous movie ratings.

## 🚀 Live Demo

**Try the application here:**

[Movie Recommendation System – Live App](https://movierecommendationsystem-iyxkymwjeqykxxye9hnwfs.streamlit.app/)

## 📌 Project Overview

The Movie Recommendation System helps users discover movies based on their rating history.

It implements two major Collaborative Filtering techniques:

- **User-User Collaborative Filtering:** Finds users with similar movie preferences and recommends movies they liked.
- **Item-Item Collaborative Filtering:** Finds movies similar to the movies a user has already rated.
- **Hybrid Recommendation System:** Combines both approaches to generate the final Top 5 movie recommendations.

Users enter their MovieLens User ID to receive personalized movie recommendations.

## ✨ Features

- User ID-based movie recommendations.
- User-User Collaborative Filtering.
- Item-Item Collaborative Filtering.
- Hybrid Recommendation Algorithm.
- Top 5 movie recommendations.
- Recommendation scores displayed out of 5.
- Interactive Streamlit web application.
- Automatic MovieLens dataset download.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Cleaning and Manipulation |
| NumPy | Numerical Operations |
| Matplotlib | Data Visualization |
| Seaborn | Exploratory Data Analysis |
| Scikit-learn | Cosine Similarity |
| Streamlit | Web Application |
| Jupyter Notebook | Model Development |

## 📂 Project Structure

```text
Movie-Recommendation-System/
│
├── dataset/
│
├── notebooks/
│   └── model.ipynb
│
├── app.py
├── recommender.py
├── requirements.txt
└── README.md
```

**Note:** The dataset is downloaded automatically when the application runs for the first time. Therefore, the dataset files do not need to be uploaded to GitHub.

## 📊 Dataset

**Dataset:** MovieLens Latest Small Dataset

**Source:** GroupLens Research

[Download MovieLens Dataset](https://grouplens.org/datasets/movielens/latest/)

The dataset contains:

- Movie information.
- User IDs.
- Movie IDs.
- User movie ratings.
- Movie titles and genres.

The application downloads the `ml-latest-small` dataset automatically from GroupLens.

## ⚙️ Recommendation Techniques

### 1. User-User Collaborative Filtering

This technique identifies users with similar movie preferences.

Steps:
1. Create a User-Movie Rating Matrix.
2. Calculate Cosine Similarity between users.
3. Identify the Top 5 similar users.
4. Find movies they rated but the target user has not watched.
5. Calculate weighted recommendation scores.
6. Generate the Top 5 recommendations.

### 2. Item-Item Collaborative Filtering

This technique identifies movies with similar rating patterns.

Steps:
1. Create a Movie-User Rating Matrix.
2. Calculate Cosine Similarity between movies.
3. Identify movies similar to the user's watched movies.
4. Calculate weighted recommendation scores.
5. Generate the Top 5 recommendations.

### 3. Hybrid Recommendation System

The Hybrid Recommendation System combines the results from User-User and Item-Item Collaborative Filtering.

It calculates the average score when a movie appears in both methods and ranks the final recommendations.

## 👤 Supported User IDs

The following are verified example User IDs that successfully generated recommendations during testing:

| User ID | Status |
|---|---|
| 28 | Tested Successfully |
| 188 | Tested Successfully |
| 265 | Tested Successfully |
| 1048 | Tested Successfully |

**Important:** These are example IDs, not the complete list of supported users.

The project uses the Top 500 users and Top 1000 movies to reduce memory usage during similarity calculations. Therefore, only users available in the filtered User-Movie Matrix can receive recommendations.

A User ID outside this filtered dataset will display a valid User ID warning.

## 💻 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/Movie-Recommendation-System.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Movie-Recommendation-System
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🖥️ How to Use

1. Open the Movie Recommendation System.
2. Enter a supported MovieLens User ID.
3. Click the **Recommend Movies** button.
4. View your Top 5 recommended movies.
5. Explore the recommendation scores.

## 🎯 Project Learning Outcomes

Through this project, I gained practical experience in:

- Data loading and preprocessing.
- Handling missing values and duplicate records.
- Exploratory Data Analysis (EDA).
- Data merging and transformation.
- Pivot tables and rating matrices.
- Cosine Similarity.
- User-User Collaborative Filtering.
- Item-Item Collaborative Filtering.
- Hybrid Recommendation Systems.
- Building web applications using Streamlit.
- Deploying Python applications using Streamlit Community Cloud.
- Managing project code using Git and GitHub.

## 🔮 Future Improvements

- Allow new users to register and rate movies.
- Improve recommendations for users with limited rating history.
- Add movie genre-based filtering.
- Display movie posters.
- Improve recommendation accuracy and performance.
- Support a larger MovieLens dataset.

## 👨‍💻 Author

**Manikandan R**

B.Tech – Information Technology

Interested in Data Analytics, Python, Machine Learning, and Artificial Intelligence.

---

⭐ If you find this project interesting, feel free to explore the repository and try the live application!

**Live Application:** [Movie Recommendation System](https://movierecommendationsystem-iyxkymwjeqykxxye9hnwfs.streamlit.app/)