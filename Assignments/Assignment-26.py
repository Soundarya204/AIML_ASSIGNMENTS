# Assignment for (03/04/2026)

# Assignment Name: NLP Mini App

# Question:Build a simple NLP mini application (chatbot / fake news detector / keyword extractor).

# Description:Create a basic NLP-based application. Here, we implement a simple keyword extractor chatbot.

from sklearn.feature_extraction.text import TfidfVectorizer

# Sample text
text = """
Artificial Intelligence is transforming the world. 
AI helps in automation, healthcare, and education.
"""

# TF-IDF Keyword Extraction
vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform([text])

# Get keywords
keywords = vectorizer.get_feature_names_out()

print("Extracted Keywords:")
print(keywords)

# Simple chatbot
def chatbot():
    print("Chatbot: Ask me about AI (type 'exit' to quit)")
    while True:
        user = input("You: ")
        if user.lower() == "exit":
            break
        elif "ai" in user.lower():
            print("Chatbot: AI is transforming industries!")
        else:
            print("Chatbot: I can only answer about AI.")

chatbot()