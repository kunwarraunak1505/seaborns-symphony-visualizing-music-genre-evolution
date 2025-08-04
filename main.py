import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Generate synthetic data
data = {
    'Year': [1960, 1970, 1980, 1990, 2000, 2010, 2020],
    'Genre': ['Rock', 'Disco', 'Pop', 'Grunge', 'Pop', 'Hip Hop', 'Pop'],
    'Danceability': [0.6, 0.8, 0.7, 0.5, 0.85, 0.9, 0.75],
    'Energy': [0.8, 0.9, 0.75, 0.6, 0.8, 0.95, 0.8],
    'Acousticness': [0.2, 0.1, 0.3, 0.4, 0.2, 0.15, 0.25]
}
df = pd.DataFrame(data)


#Error Handling for missing or invalid data.  Synthetic data is unlikely to have this issue, but real-world data might.
if df.isnull().values.any():
    print("Warning: DataFrame contains missing values.  Imputation or removal may be necessary for accurate visualization.")
    #Example imputation: df.fillna(df.mean(), inplace=True)

if not pd.api.types.is_numeric_dtype(df['Year']):
    print("Error: 'Year' column is not numeric. Please ensure it's in a numeric format.")
    exit()

# Create visualizations
plt.figure(figsize=(12, 6))

# Line plot of Danceability over time
plt.subplot(1, 2, 1)
sns.lineplot(x='Year', y='Danceability', hue='Genre', data=df, marker='o')
plt.title('Danceability of Genres Over Time')
plt.xlabel('Year')
plt.ylabel('Danceability')

# Scatter plot of Energy vs. Acousticness, colored by genre
plt.subplot(1, 2, 2)
sns.scatterplot(x='Energy', y='Acousticness', hue='Genre', data=df, size='Year', sizes=(20, 100))
plt.title('Energy vs. Acousticness by Genre')
plt.xlabel('Energy')
plt.ylabel('Acousticness')

plt.tight_layout()
plt.show()

#Further analysis could include statistical tests (e.g., correlation) or more sophisticated visualizations (e.g., facet grids).