import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Movie dataset
movies = {
    "title": [
        "Avengers",
        "Avengers: Age of Ultron",
        "Iron Man",
        "Iron Man 2",
        "Thor",
        "Thor: The Dark World",
        "Captain America",
        "Guardians of the Galaxy",
        "Black Panther",
        "Doctor Strange"
    ],
    "genre": [
        "action superhero adventure",
        "action superhero adventure",
        "action superhero science fiction",
        "action superhero science fiction",
        "action superhero fantasy",
        "action superhero fantasy",
        "action superhero adventure",
        "action superhero space adventure",
        "action superhero adventure",
        "action superhero fantasy"
    ]
}

# Create DataFrame
df = pd.DataFrame(movies)

# Convert genres into numerical features
vectorizer = TfidfVectorizer()
feature_matrix = vectorizer.fit_transform(df["genre"])

# Calculate similarity between movies
similarity = cosine_similarity(feature_matrix)


# Recommendation function
def recommend_movies(movie_name, number_of_recommendations=5):

    movie_name = movie_name.lower()

    # Find the movie
    matching_movies = df[
        df["title"].str.lower().str.contains(movie_name, na=False)
    ]

    if matching_movies.empty:
        print("\nMovie not found.")
        print("Please choose a movie from the available list.")
        return

    movie_index = matching_movies.index[0]

    # Get similarity scores
    similarity_scores = list(enumerate(similarity[movie_index]))

    # Sort by similarity
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    print("\nRecommended Movies:")
    count = 0

    for index, score in similarity_scores:

        # Don't recommend the same movie
        if index == movie_index:
            continue

        print(f"{count + 1}. {df.iloc[index]['title']}")
        count += 1

        if count == number_of_recommendations:
            break


# Main program
print("==========================================")
print("       MOVIE RECOMMENDATION SYSTEM")
print("==========================================")

print("\nAvailable Movies:")

for movie in df["title"]:
    print("-", movie)

while True:

    movie_name = input(
        "\nEnter a movie name (or type 'exit' to quit): "
    )

    if movie_name.lower() == "exit":
        print("\nThank you for using the Movie Recommendation System!")
        break

    recommend_movies(movie_name)