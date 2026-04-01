 🎧 Spotify Tracks Data Analysis Project

📌 Project Overview

This project focuses on analyzing a Spotify tracks dataset to understand patterns in music features such as danceability, energy, tempo, and popularity.
The goal is to clean raw data, perform exploratory data analysis (EDA), and extract meaningful insights using Python.

---
 🎯 Objectives

* Handle missing values, duplicates, and outliers
* Perform data preprocessing using Python
* Visualize key features using graphs
* Identify relationships between musical attributes
* Generate insights and tell a story using data

---

🛠️ Tools & Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* VS Code / Jupyter Notebook

---

📂 Dataset Description

The dataset contains Spotify track information with the following features:

* `track_id` – Unique identifier of the track
* `artists` – Artist name
* `album_name` – Album name
* `track_name` – Track title
* `popularity` – Popularity score (0–100)
* `duration_ms` – Duration of the track
* `explicit` – Explicit content (True/False)
* `danceability`, `energy`, `loudness`, `tempo`, `valence` – Audio features
* `speechiness`, `acousticness`, `instrumentalness`, `liveness` – Additional audio metrics
* `track_genre` – Genre of the track

---

🔄 Data Preprocessing Steps

* Removed missing values from critical columns
* Filled missing values using median for less critical features
* Removed duplicate tracks using `track_id`
* Filtered out unrealistic values (outliers)
* Converted categorical columns to appropriate data types

---

 📊 Exploratory Data Analysis (EDA)

The following visualizations were created:

* Distribution plots of numerical features
* Scatter plots (Danceability vs Energy, Loudness vs Energy, Tempo vs Danceability)
* Bar chart of top genres
* Box plot of popularity by genre
* Correlation heatmap

---

 🔍 Key Insights

* Higher energy songs tend to be more danceable
* Loudness and energy are strongly correlated
* Most songs have a tempo between 90–130 BPM
* Popular genres like Pop and Hip-Hop dominate the dataset
* Popularity is not strongly dependent on audio features alone


This project demonstrated how raw data can be transformed into meaningful insights through preprocessing and visualization.
It highlights the importance of data cleaning and exploratory analysis in understanding real-world datasets.