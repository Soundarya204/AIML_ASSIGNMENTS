# Task  for (09/04/2026)

# Task Name: Image Editor Tool (Chat-Based MAS)

# Question:Convert the image editor project into a chat-based Multi-Agent System (MAS) with roles: researcher, writer, reviewer.

# 🤖// Chat-Based Multi-Agent System (MAS)

# 🧑‍🔬// Researcher

# 1.Analyzes the image editor project
# 2.Identifies required operations:
# 3.Load image
# 4.Convert to grayscale
# 5.Apply blur
# 6.Detect edges
# 7.Suggests best approach using OpenCV

# ✍️// Writer

# 1.Converts ideas into structured workflow
# 2.Defines step-by-step process:
# 3.Load image
# 4.Convert to grayscale
# 5.Apply Gaussian blur
# 6.Apply Canny edge detection
# 7.Display results

# 🧑‍⚖️// Reviewer

# 1.Checks correctness of workflow
# 2.Ensures all required features are included
# 3.Confirms output steps are logical and complete
# 4.Gives final approval

# 💬// Chat-Based Flow

# Researcher: “We need image loading, grayscale, blur, and edge detection.”
# Writer: “I will structure it into step-by-step processing flow.”
# Reviewer: “Approved. The design is correct and complete.”

# Chat-based Multi-Agent System (MAS)

import cv2
import matplotlib.pyplot as plt

# 🧑‍🔬 Researcher
def researcher():
    return "sample.jpg"

# 🖼️ Writer (Image Processing)
def writer(image_path):
    img = cv2.imread(image_path)

    if img is None:
        return None

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 100, 200)

    return img, gray, blur, edges

# 🧑‍⚖️ Reviewer
def reviewer(result):
    if result is None:
        return "Rejected ❌ Image not found"
    return "Approved ✅ Image processed successfully"

# 🚀 MAS Flow
image_path = researcher()
result = writer(image_path)

print("Reviewer:", reviewer(result))

# 📊 Show images 
if result is not None:
    img, gray, blur, edges = result

    plt.figure(figsize=(10,5))

    plt.subplot(1,4,1)
    plt.title("Original")
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.axis('off')

    plt.subplot(1,4,2)
    plt.title("Gray")
    plt.imshow(gray, cmap='gray')
    plt.axis('off')

    plt.subplot(1,4,3)
    plt.title("Blur")
    plt.imshow(blur, cmap='gray')
    plt.axis('off')

    plt.subplot(1,4,4)
    plt.title("Edges")
    plt.imshow(edges, cmap='gray')
    plt.axis('off')

    plt.show()