# Task for (23/03/2026)
# //Question:

# Train a Mini Word2Vec Model

# //Task:

# Create your own small dataset of at least 15 sentences on any topic like:

# sports
# food
# movies
# college life

#// Train a Word2Vec model and print:

# vector of one word
# 5 most similar words for any chosen word

# //Expected outcome: understand how embeddings are learned from context. 

from gensim.models import Word2Vec

# -------- Dataset (15 sentences - college life) --------
sentences = [
    "college life is fun",
    "i love my college",
    "friends make college life amazing",
    "we study in the library",
    "exams are stressful",
    "canteen food is tasty",
    "group study helps learning",
    "teachers guide students",
    "projects improve skills",
    "placements are important",
    "we enjoy college events",
    "sports are part of college",
    "learning new skills is exciting",
    "college gives good memories",
    "hard work leads to success"
]

# -------- Tokenize --------
data = [s.split() for s in sentences]

# -------- Train Word2Vec --------
model = Word2Vec(data, vector_size=50, window=3, min_count=1)

# -------- Vector of a Word --------
print("Vector for 'college':")
print(model.wv['college'])

# -------- Similar Words --------
print("\nMost similar words to 'college':")
print(model.wv.most_similar('college', topn=5))