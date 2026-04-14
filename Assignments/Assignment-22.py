# Assignment  for (26/03/2026)

# Assignment Name: Movie Review Analyzer

# Question:Build a simple sentiment analyzer and test it on 5 reviews.

# Description:Analyze whether a movie review is Positive or Negative using a basic model.

from textblob import TextBlob

reviews = [
    "The movie was amazing and full of action",
    "I hated the movie, it was boring",
    "It was okay, not great but not bad",
    "Fantastic acting and story",
    "Worst movie ever"
]

for review in reviews:
    blob = TextBlob(review)
    sentiment = blob.sentiment.polarity
    
    if sentiment > 0:
        result = "Positive"
    elif sentiment < 0:
        result = "Negative"
    else:
        result = "Neutral"
    
    print(f"Review: {review}")
    print(f"Sentiment: {result}\n")