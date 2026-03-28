# Task for (13/03/2026)
# //Question:

# Task Name: Build Text Preprocessing Tool

# //Create a program that:

# //Input:
# "I am learning NLP and it is very exciting!!!"

# //Your program should:

# convert to lowercase
# remove punctuation
# tokenize text
# remove stopwords
# apply stemming

# //Output example:
# ['learn','nlp','excit']

import string
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
import nltk

# download once (first time only)
nltk.download('stopwords')

# -------- Input --------
text = "I am learning NLP and it is very exciting!!!"

# -------- Lowercase --------
text = text.lower()

# -------- Remove punctuation --------
text = text.translate(str.maketrans("", "", string.punctuation))

# -------- Tokenize --------
words = text.split()

# -------- Remove stopwords --------
stop_words = set(stopwords.words('english'))
words = [w for w in words if w not in stop_words]

# -------- Stemming --------
ps = PorterStemmer()
words = [ps.stem(w) for w in words]

# -------- Output --------
print(words)