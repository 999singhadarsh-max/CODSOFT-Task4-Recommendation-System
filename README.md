\# CODSOFT Task 4 - Movie Recommendation System



\## Project Overview



This project is a simple Movie Recommendation System developed using Python as part of the CODSOFT internship.



The system recommends movies to users based on the similarity of their genres. It uses content-based filtering to find movies that are similar to the movie entered by the user.



\## Features



\- Movie recommendations based on user input

\- Content-based filtering

\- TF-IDF Vectorization

\- Cosine Similarity

\- Multiple movie searches

\- Simple command-line interface

\- Handles movies that are not available in the dataset



\## Technologies Used



\- Python

\- Pandas

\- Scikit-learn

\- TF-IDF Vectorizer

\- Cosine Similarity



\## How It Works



1\. A dataset containing movie titles and genres is created.

2\. Movie genres are converted into numerical features using TF-IDF Vectorization.

3\. Cosine Similarity is used to calculate similarity between movies.

4\. The user enters a movie name.

5\. The system finds similar movies.

6\. The top 5 recommended movies are displayed.



\## How to Run



Install the required libraries:



```bash

pip install pandas

pip install scikit-learn

