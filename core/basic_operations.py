# core/basic_operations.py
import cv2
import numpy as np
import matplotlib.pyplot as plt
from utils.file_utils import save_image

def image_info(image):
    """Print image metadata."""
    h, w, c = image.shape
    print(f"Dimensions: {w} x {h}")
    print(f"Channels: {c}")
    print(f"Data Type: {image.dtype}")

def color_conversions(image):
    """Convert BGR image to grayscale, HSV, and binary."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

    save_image(gray, "gray.jpg")
    save_image(hsv, "hsv.jpg")
    save_image(binary, "binary.jpg")
    return gray, hsv, binary

def histogram_analysis(gray):
    """Plot grayscale histogram and apply equalization."""
    plt.figure()
    plt.title("Grayscale Histogram")
    plt.hist(gray.ravel(), 256, [0, 256])
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")
    plt.savefig("results/histogram.png")
    plt.close()

    equalized = cv2.equalizeHist(gray)
    save_image(equalized, "equalized.jpg")
    return equalized

def geometric_transformations(image):
    """Perform rotation, scaling, translation, cropping."""
    (h, w) = image.shape[:2]
    # Rotation
    M = cv2.getRotationMatrix2D((w // 2, h // 2), 15, 1)
    rotated = cv2.warpAffine(image, M, (w, h))
    # Scaling
    scaled = cv2.resize(image, None, fx=1.2, fy=1.2)
    # Translation
    M_trans = np.float32([[1, 0, 30], [0, 1, 50]])
    translated = cv2.warpAffine(image, M_trans, (w, h))
    # Cropping
    cropped = image[50:250, 50:250]

    save_image(rotated, "rotated.jpg")
    save_image(scaled, "scaled.jpg")
    save_image(translated, "translated.jpg")
    save_image(cropped, "cropped.jpg")
