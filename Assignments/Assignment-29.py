# Assignment  for(11/04/2026)

# Assignment Name: Detection Brainstorm

# Question:List 5 uses of face/object detection and design one solution.

# Description:

# Face and object detection are techniques used to identify and locate objects or faces in images/videos using computer vision.



#//5 Uses of Face/Object Detection

# 1.Face Unlock in Smartphones
# Used to unlock mobile phones using face recognition

# 2.Attendance System
# Automatically marks attendance using face detection

#3. Security Surveillance
# Detects unknown persons in CCTV cameras

# 4.Self-Driving Cars
# Detects objects like cars, pedestrians, traffic signals

#5. Medical Applications
# Detects diseases from medical images (X-ray, MRI)

# // Designed Solution

#  Smart Attendance System using Face Detection

# 🔹 Idea:
# A system that automatically records student attendance using face recognition.

# 🔹 How it works:
# Capture image using camera
# Detect faces in the image
# Match with stored database
# Mark attendance automatically


# 🔹 Advantages:
# Saves time
# No manual work
# Accurate and fast

#// Conclusion

# Face and object detection play an important role in automation and security. 
# It improves efficiency and reduces human effort in many real-life applications.

import cv2

# Load pre-trained face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Load image
img = cv2.imread("sample1.jpg")

if img is None:
    print("Image not found ❌")
else:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    print("Number of faces detected:", len(faces))

    # Draw rectangles
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)

    # Show image
    cv2.imshow("Face Detection", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()