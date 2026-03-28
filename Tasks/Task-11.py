# Task  for (16/03/2026)
# //Question:

# Sentiment Vectorization

# // Dataset:

# I love this movie
# This movie is terrible
# Amazing acting
# Worst film ever

# //Students must:

# Apply Bag of Words
# Apply TF-IDF
# Print matrices
# Compare results

# //Extra:

# Visualize using pandas dataframe

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

# -------- Dataset --------
texts = [
    "I love this movie",
    "This movie is terrible",
    "Amazing acting",
    "Worst film ever"
]

# -------- Bag of Words --------
bow = CountVectorizer()
bow_matrix = bow.fit_transform(texts)

print("Bag of Words Vocabulary:")
print(bow.get_feature_names_out())

print("\nBag of Words Matrix:")
print(bow_matrix.toarray())

# -------- Convert to DataFrame --------
bow_df = pd.DataFrame(bow_matrix.toarray(), columns=bow.get_feature_names_out())
print("\nBOW DataFrame:\n", bow_df)

# -------- TF-IDF --------
tfidf = TfidfVectorizer()
tfidf_matrix = tfidf.fit_transform(texts)

print("\nTF-IDF Vocabulary:")
print(tfidf.get_feature_names_out())

print("\nTF-IDF Matrix:")
print(tfidf_matrix.toarray())

# -------- Convert to DataFrame --------
tfidf_df = pd.DataFrame(tfidf_matrix.toarray(), columns=tfidf.get_feature_names_out())
print("\nTF-IDF DataFrame:\n", tfidf_df)