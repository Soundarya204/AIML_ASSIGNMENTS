#Assignment for (10/03/2026)
#Assignment Name: Spam Classifier Thinking

#Question:Design a spam detection system: features, data needed, possible mistakes.


#Description:This assignment explains how a spam detection system works by identifying important features, required data, and possible errors in prediction.

#📌 1. Features (What model looks at)
#Presence of spam keywords (free, win, offer, money)
#Number of links in message
#Length of message
#Use of capital letters (e.g., “WIN NOW”)
#Special characters (!, $$$, etc.)
#Sender information

#📌 2. Data Needed
#Collection of spam messages
#Collection of normal (ham) messages
#Labeled dataset (spam / not spam)
#Data from emails, SMS, or chat messages


#📌 3. Possible Mistakes
#False Positive: Normal message marked as spam
#False Negative: Spam message marked as normal
#Ambiguous messages (hard to classify)
#New types of spam not seen in training data

# Simple keyword-based spam checker

message = input("Enter message: ").lower()

spam_words = ["win", "free", "offer", "money"]

if any(word in message for word in spam_words):
    print("Spam Message")
else:
    print("Not Spam")