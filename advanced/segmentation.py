# advanced/segmentation.py
import cv2
from utils.file_handler import save_image

def segment_image(gray):
    """Apply global and Otsu thresholding segmentation."""
    _, th_global = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)
    _, th_otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    save_image(th_global, "threshold_global.jpg")
    save_image(th_otsu, "threshold_otsu.jpg")

    return th_global, th_otsu
