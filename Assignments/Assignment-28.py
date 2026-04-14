# Assignment for (08/04/2026)

# Assignment Name: Image Filter Lab

# Question: Apply grayscale, blur, and edge detection using OpenCV.

# Description:Perform basic image processing and compare before/after outputs.

import cv2

# Load image
img = cv2.imread("sample.jpg")

# Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Blur
blur = cv2.GaussianBlur(gray, (5,5), 0)

# Edge Detection
edges = cv2.Canny(blur, 100, 200)

# Show results
cv2.imshow("Original", img)
cv2.imshow("Grayscale", gray)
cv2.imshow("Blur", blur)
cv2.imshow("Edges", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()