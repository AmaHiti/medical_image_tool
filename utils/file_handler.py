# utils/file_utils.py
import cv2
import os

def load_image(path):
    """Load an image from the given path."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Image not found at: {path}")
    image = cv2.imread(path)
    print(f"Loaded image: {path}")
    return image

def save_image(image, filename, folder="results"):
    """Save an image into the results folder."""
    if not os.path.exists(folder):
        os.makedirs(folder)
    save_path = os.path.join(folder, filename)
    cv2.imwrite(save_path, image)
    print(f"Saved: {save_path}")
