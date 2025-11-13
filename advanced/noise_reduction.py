# advanced/noise_reduction.py
import cv2
from utils.file_utils import save_image

def apply_filters(gray):
    """Apply Gaussian, Median, and Average filters."""
    gaussian = cv2.GaussianBlur(gray, (5, 5), 0)
    median = cv2.medianBlur(gray, 5)
    average = cv2.blur(gray, (5, 5))

    save_image(gaussian, "gaussian_blur.jpg")
    save_image(median, "median_blur.jpg")
    save_image(average, "average_blur.jpg")

    return gaussian, median, average
