# Task for (17/03/2026)
# //Question:

# data = {
# "text": [
# "I love this product",
# "This is amazing",
# "Worst experience ever",
# "I hate this",
# "Very good service",
# "Not satisfied",
# "Excellent quality",
# "Bad product",
# "It is okay"
# ],

# "label": [
# "positive",
# "positive",
# "negative",
# "negative",
# "positive",
# "negative",
# "positive",
# "negative",
# "Neutral"
# ]
# }

# Task Name: Movie Review Classifier

# Build a model:

# Dataset: 20+ sentences

# Classes: Positive / Negative / Neutral

# Bonus:
# Use TF-IDF instead of CountVectorize

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# -------- Dataset --------
data = {
    "text": [
        "I love this product",
        "This is amazing",
        "Worst experience ever",
        "I hate this",
        "Very good service",
        "Not satisfied",
        "Excellent quality",
        "Bad product",
        "It is okay"
    ],
    "label": [
        "positive",
        "positive",
        "negative",
        "negative",
        "positive",
        "negative",
        "positive",
        "negative",
        "neutral"
    ]
}

df = pd.DataFrame(data)

# -------- TF-IDF --------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["text"])
y = df["label"]

# -------- Train-Test Split --------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

# -------- Train Model --------
model = MultinomialNB()
model.fit(X_train, y_train)

# -------- Accuracy --------
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# -------- Predict New Sentence --------
new_text = ["I really love this service"]
new_vec = vectorizer.transform(new_text)
prediction = model.predict(new_vec)

print("Prediction:", prediction[0])