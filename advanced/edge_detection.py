# advanced/edge_detection.py
import cv2
import numpy as np
from utils.file_handler import save_image

def detect_edges(gray):
    """Detect edges using Sobel, Canny, and sharpening."""
    sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=5)
    sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=5)
    sobel_combined = cv2.magnitude(sobelx, sobely)

    edges = cv2.Canny(gray, 100, 200)

    kernel = np.array([[0, -1, 0],
                       [-1, 5, -1],
                       [0, -1, 0]])
    sharpened = cv2.filter2D(gray, -1, kernel)

    save_image(sobel_combined, "sobel_edges.jpg")
    save_image(edges, "canny_edges.jpg")
    save_image(sharpened, "sharpened.jpg")

    return sobel_combined, edges, sharpened
