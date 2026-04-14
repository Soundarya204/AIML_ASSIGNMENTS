# Assignment  for(06/04/2026)

# Assignment Name: Image as Numbers

# Question:Load an image and display its shape, pixel values, and channels.

# Description:Understand how images are represented as numerical arrays in Python.

import cv2
import matplotlib.pyplot as plt

# Load image from same folder
img = cv2.imread("sample.jpg")

# Check image
if img is None:
    print("Error: Image not found ❌")
else:
    print("Image loaded successfully ✅")

    # Shape
    print("Image Shape:", img.shape)

    # Pixel values (first 5x5)
    print("Pixel Values:\n", img[0:5, 0:5])

    # Split channels
    b, g, r = cv2.split(img)

    print("Blue Channel Shape:", b.shape)
    print("Green Channel Shape:", g.shape)
    print("Red Channel Shape:", r.shape)

    # Show image (correct color)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    plt.imshow(img_rgb)
    plt.title("Original Image")
    plt.axis('off')
    plt.show()