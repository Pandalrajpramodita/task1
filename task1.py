import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# Excel ya CSV path
df = pd.read_csv(r"D:\spotify xx\dataset.csv")


# Preview
print(df.head())      # first 5 rows
print(df.info())      # data types aur missing info
print(df.describe())  # numeric columns summary

print(df.isnull().sum())

critical_cols = ['popularity','danceability','energy','loudness','tempo','valence']
df = df.dropna(subset=critical_cols)
fill_cols = ['duration_ms','speechiness','acousticness','instrumentalness','liveness']

for col in fill_cols:
    df[col] = df[col].fillna(df[col].median())

print(df.duplicated(subset=['track_id']).sum())

df = df.drop_duplicates(subset=['track_id'])

df = df[df['tempo'] <= 200]

df = df[(df['danceability'] >= 0) & (df['danceability'] <= 1)]

df = df[df['popularity'] >= 0]

df = df[(df['loudness'] >= -60) & (df['loudness'] <= 0)]

cat_cols = ['track_genre','artists','explicit','mode']

for col in cat_cols:
    df[col] = df[col].astype('category')

    print(df.info())

    numeric_features = ['danceability','energy','loudness','tempo','valence','popularity']

for feature in numeric_features:
    plt.figure(figsize=(6,4))
    sns.histplot(df[feature], kde=True, bins=30)
    plt.title(f'Distribution of {feature}')
    plt.show()

    plt.figure(figsize=(6,4))
sns.scatterplot(data=df, x='danceability', y='energy', alpha=0.7)
plt.title('Danceability vs Energy')
plt.show()

plt.figure(figsize=(6,4))
sns.scatterplot(data=df, x='loudness', y='energy', alpha=0.7)
plt.title('Loudness vs Energy')
plt.show()

plt.figure(figsize=(6,4))
sns.scatterplot(data=df, x='tempo', y='danceability', alpha=0.7)
plt.title('Tempo vs Danceability')
plt.show()

top_genres = df['track_genre'].value_counts().nlargest(10)

plt.figure(figsize=(6,4))
sns.barplot(x=top_genres.index, y=top_genres.values)
plt.xticks(rotation=45)
plt.title('Top 10 Genres by Count')
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(data=df[df['track_genre'].isin(top_genres.index)],
            x='track_genre', y='popularity')
plt.xticks(rotation=45)
plt.title('Popularity by Genre')
plt.show()

plt.figure(figsize=(8,6))
sns.heatmap(df[numeric_features].corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Heatmap')
plt.show()