# Task for (02/04/2026)

# Task Name: Image Editor Tool

# Question:Build an app that loads image, converts to grayscale, applies blur, and shows edges.

import cv2
import matplotlib.pyplot as plt

# Load image
img = cv2.imread("sample.jpg")

if img is not None:
    # Grayscale (Blue, Green, Red → Gray)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Blur
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # Edge detection
    edges = cv2.Canny(blur, 100, 200)

    # Show images
    plt.figure(figsize=(10,5))

    plt.subplot(1,3,1)
    plt.title("Grayscale")
    plt.imshow(gray, cmap='gray')
    plt.axis('off')

    plt.subplot(1,3,2)
    plt.title("Blur")
    plt.imshow(blur, cmap='gray')
    plt.axis('off')

    plt.subplot(1,3,3)
    plt.title("Edges")
    plt.imshow(edges, cmap='gray')
    plt.axis('off')

    plt.show()
else:
    print("Image not found")