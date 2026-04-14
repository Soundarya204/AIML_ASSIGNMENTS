# Assignment for (27/03/2026)

# Assignment Name: Semantic Meaning

# Question:Find 5 word pairs and explain their semantic similarity.

# Description:Compare meanings of words using NLP techniques.

from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer

word_pairs = [
    ("car", "automobile"),
    ("king", "queen"),
    ("dog", "puppy"),
    ("happy", "joyful"),
    ("computer", "laptop")
]

vectorizer = CountVectorizer().fit_transform([w for pair in word_pairs for w in pair])
vectors = vectorizer.toarray()

for i in range(0, len(vectors), 2):
    sim = cosine_similarity([vectors[i]], [vectors[i+1]])[0][0]
    print(f"{word_pairs[i//2][0]} - {word_pairs[i//2][1]} similarity: {sim}")