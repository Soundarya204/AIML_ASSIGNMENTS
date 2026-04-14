# Assignment  for (24/03/2026)

# Assignment Name: Word Importance Explorer

# Question:Use TF-IDF on 5 documents and identify top keywords.

# Description:Apply TF-IDF (Term Frequency–Inverse Document Frequency) to find important words in multiple documents and explain why they are important.


from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

# 5 sample documents
docs = [
    "AI is the future of technology",
    "Machine learning is a part of AI",
    "AI helps in automation and innovation",
    "Deep learning advances AI applications",
    "Technology and AI are transforming industries"
]

# TF-IDF
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(docs)

# Convert to DataFrame
df = pd.DataFrame(X.toarray(), columns=vectorizer.get_feature_names_out())

print(df)

# Top keywords per document
for i, row in df.iterrows():
    print(f"\nDocument {i+1} Top Words:")
    print(row.sort_values(ascending=False).head(3))

