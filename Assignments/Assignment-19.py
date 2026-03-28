#Assignment for(20/03/2026)
#Assignment Name: Text Challenges

#Question: Collect 20 messy sentences and identify slang, emojis, typos; explain preprocessing needed
#Description: Analyze messy text and explain the steps to clean it for NLP tasks

import pandas as pd
import re
import emoji

# -------- Manual Dataset of 20 Messy Sentences --------
sentences = [
    "Heyyy, u comin to da party? 😎",
    "I'm sooooo tired!!!",
    "Luv this song 😍",
    "Cant w8 4 the movie nxt wk",
    "OMG!!! This is awsm 😂",
    "Helo, hw r u?",
    "I dunno what 2 do 😢",
    "Gonna b late 2day, sry",
    "Thx 4 ur help!",
    "Whatsup? Long tym no c 😜",
    "Idk if I can come :(",
    "Gr8 job on ur project 👍",
    "Pls call me asap",
    "This is soooo coool 😎🔥",
    "Y r u so quiet lol",
    "I <3 coding!!!",
    "Hahaha, dat was funny 😂😂",
    "Can't believe dis happened 😱",
    "Imma go eat smth",
    "BRB, gtg!"
]

# Convert into DataFrame
df = pd.DataFrame(sentences, columns=["Sentence"])

# -------- Identify Slang --------
slang_words = ["u", "da", "luv", "cant", "w8", "nxt", "omg", "idk", "gr8", "pls", "y", "smth", "gtg", "brb", "imma"]
def detect_slang(sentence):
    words = sentence.lower().split()
    return [w for w in words if w in slang_words]

df['Slang'] = df['Sentence'].apply(detect_slang)

# -------- Identify Emojis --------
def extract_emoji(text):
    return [c for c in text if c in emoji.EMOJI_DATA]

df['Emojis'] = df['Sentence'].apply(extract_emoji)

# -------- Identify Typos (simple heuristic: words not in dictionary) --------
# Using a small sample dictionary for demo
dictionary = ["hey", "you", "coming", "to", "the", "party", "i", "am", "so", "tired",
              "this", "is", "song", "can't", "wait", "for", "movie", "next", "week",
              "help", "long", "time", "no", "job", "on", "your", "project", "call",
              "me", "asap", "coool", "quiet", "love", "coding", "that", "was", "funny",
              "believe", "dis", "happened", "eat", "something", "gonna", "be", "late", "today", "sorry"]

def detect_typos(sentence):
    words = re.findall(r'\b\w+\b', sentence.lower())
    return [w for w in words if w not in dictionary and w not in slang_words]

df['Typos'] = df['Sentence'].apply(detect_typos)

# -------- Display Results --------
print("Text Challenges Analysis:")
print(df)

# -------- Explanation of Preprocessing Needed --------
print("\nPreprocessing Steps Needed:")
print("1. Convert text to lowercase for uniformity.")
print("2. Remove or replace slang with standard words.")
print("3. Remove emojis or convert them to text labels.")
print("4. Correct typos using spell-check or dictionary mapping.")
print("5. Remove punctuation and extra spaces.")

#//Explanation:
#Slang Detection: Finds words like “u”, “da”, “w8”, etc.
#Emoji Extraction: Finds emojis like 😎, 😂, 🔥.
#Typos: Words not in the sample dictionary and not slang are flagged.
#Preprocessing Needed: Lowercase, correct slang/typos, remove emojis, remove punctuation.