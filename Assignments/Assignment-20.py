#Assignment  for (21/03/2026)
#Assignment Name: Build a Text Cleaner

#Question: Write code to remove punctuation, lowercase text, remove stopwords, and test it
#Description: Clean messy text to make it ready for NLP tasks

import pandas as pd
import string

# -------- Manual Dataset of 10 Sentences --------
sentences = [
    "Hey there! How's it going???",
    "I LUV Python programming 😍!!!",
    "This is soooo coool, can't believe it...",
    "Pls call me ASAP!!!",
    "I dunno what to do 🤔",
    "OMG!!! This is amazing 😎🔥",
    "Hahaha, dat was funny 😂😂",
    "I <3 coding!!!",
    "Text cleaning is important, right?",
    "BRB, gtg now!"
]

df = pd.DataFrame(sentences, columns=["Original"])

# -------- Stopwords List (small demo version) --------
stopwords = ["i", "is", "it", "to", "me", "the", "what", "now"]

# -------- Text Cleaning Function --------
def clean_text(text):
    # Convert to lowercase
    text = text.lower()
    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))
    # Remove stopwords
    words = text.split()
    words = [w for w in words if w not in stopwords]
    # Join words back to string
    return " ".join(words)

df['Cleaned'] = df['Original'].apply(clean_text)

# -------- Display Results --------
print("Text Cleaning Results:")
print(df)


#//Explanation of Preprocessing Steps

#Lowercasing: Converts all text to lowercase for uniformity.
#Remove Punctuation: Cleans up symbols like ! ? , . '.
#Remove Stopwords: Removes common words that don’t add meaning (like i, is, to).
#Result: Cleaned text ready for NLP tasks like tokenization, vectorization, or sentiment analysis.