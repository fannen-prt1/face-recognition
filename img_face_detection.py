import numpy
import matplotlib.pyplot as plt
import cv2
from PIL import Image
import pandas as pd
import os

def detect_faces(img, scaleFactor=1.3, minNeighbors=8, minSize=(50,50)):
    """
    Detect faces in an image and draw rectangles around them.
    
    Args:
        img: numpy array (BGR format from cv2.imread or RGB)
        scaleFactor: detection scale factor (default 1.3)
        minNeighbors: min neighbors for detection (default 8)
        minSize: minimum face size (default (50,50))
    
    Returns:
        img_with_faces: image with rectangles drawn
        num_faces: number of faces detected
    """
    # Convert to BGR if needed (check if RGB)
    if len(img.shape) == 3 and img.shape[2] == 3:
        # Assume it might be RGB, convert to ensure BGR
        img_bgr = img.copy()
    else:
        img_bgr = img.copy()
    
    # Convert to grayscale
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # Load face classifier
    face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    # Detect faces
    faces = face_classifier.detectMultiScale(gray, scaleFactor=scaleFactor, minNeighbors=minNeighbors, minSize=minSize)
    
    # Draw rectangles
    for (x, y, w, h) in faces:
        cv2.rectangle(img_bgr, (x, y), (x+w, y+h), (0, 255, 0), 4)
    
    return img_bgr, len(faces)

# Main execution
if __name__ == "__main__":
    image_path = "image2.jpg"
    img = cv2.imread(image_path)
    print(img.shape)
    
    # Detect faces with optimized parameters
    img_with_faces, num_faces = detect_faces(img, scaleFactor=1.3, minNeighbors=8, minSize=(50,50))
    
    print(f"Detected {num_faces} face(s)")
    
    # Display result
    plt.figure(figsize=(20,10))
    plt.imshow(cv2.cvtColor(img_with_faces, cv2.COLOR_BGR2RGB))
    plt.axis("off")
    plt.show()