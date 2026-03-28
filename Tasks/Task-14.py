# Task  for (25/03/2026)
# //Question:

# Task Name: Build Smarter Text Generator

# //Improve mini LLM:

# //Add:

# Sentence input from user
# Better prediction logic
# Generate 10-word sentence

import random

# -------- Small Dataset --------
sentences = [
    "college life is fun and exciting",
    "machine learning is very powerful",
    "students enjoy learning new things",
    "python programming is easy to learn",
    "data science is the future"
]

# -------- Create Word List --------
words = []
for s in sentences:
    words.extend(s.split())

# -------- Build Simple Prediction Dictionary --------
next_word = {}

for i in range(len(words) - 1):
    if words[i] not in next_word:
        next_word[words[i]] = []
    next_word[words[i]].append(words[i+1])

# -------- User Input --------
start = input("Enter a word or sentence: ").lower().split()

# -------- Generate 10-word sentence --------
current = start[-1]  # last word
result = start.copy()

for _ in range(10 - len(result)):
    if current in next_word:
        current = random.choice(next_word[current])
    else:
        current = random.choice(words)
    result.append(current)

# -------- Output --------
print("Generated Sentence:")
print(" ".join(result[:10]))