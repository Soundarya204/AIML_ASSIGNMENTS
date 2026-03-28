#Assignment for (12/03/2026)
#Assignment Name: Decision Tree on Paper

#Question:Draw a decision tree predicting whether you should play outside.


#Description:This assignment requires designing a simple decision tree using conditions such as weather, temperature, and other factors to decide if it’s suitable to play outside.

#Step 1: Define factors
# 1.Weather: Sunny, Rainy, Cloudy
# 2.Temperature: Hot, Mild, Cold
# 3.Humidity: High, Normal
# 4.Wind: Strong, Weak

#Step 2: Decision Tree (Textual Representation)
#               Is it Sunny?
#              /         \
#            Yes           No
#           /               \
#  Is Temperature Mild?   Is it Rainy?
#      /      \            /       \
#   Yes        No       Yes         No
#   /           \       /           \
# Play       Don’t    Don’t        Play
# Outside    Play    Outside      Outside

#Step 3: Explanation 
#Sunny & Mild Temperature: Good day → Play outside.
#Sunny & Hot/Cold: Not comfortable → Don’t play.
#Rainy: Usually unsafe → Don’t play outside.
#Cloudy/Other Conditions: Comfortable → Play outside.


from sklearn import tree
import matplotlib.pyplot as plt

# Features: Weather, Temperature, Humidity, Wind
# Example encoding:
# Weather: Sunny=0, Rainy=1, Cloudy=2
# Temp: Hot=0, Mild=1, Cold=2
# Humidity: High=0, Normal=1
# Wind: Strong=0, Weak=1
# Play: Yes=1, No=0

X = [
    [0, 1, 1, 1],  # Sunny, Mild, Normal, Weak -> Play
    [0, 0, 0, 0],  # Sunny, Hot, High, Strong -> Don't Play
    [1, 1, 0, 1],  # Rainy, Mild, High, Weak -> Don't Play
    [2, 1, 1, 1]   # Cloudy, Mild, Normal, Weak -> Play
]

y = [1, 0, 0, 1]

clf = tree.DecisionTreeClassifier()
clf = clf.fit(X, y)

plt.figure(figsize=(10,6))
tree.plot_tree(clf, feature_names=['Weather','Temp','Humidity','Wind'], class_names=['No','Yes'], filled=True)
plt.show()