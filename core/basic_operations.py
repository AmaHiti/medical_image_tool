# core/basic_operations.py

import cv2
import numpy as np
import os
from utils.file_handler import FileHandler

# -----------------------------
#   METADATA
# -----------------------------
def image_metadata(path):
    """Return basic metadata for a file path."""
    img = cv2.imread(path)
    if img is None:
        return {}

    h, w = img.shape[:2]
    channels = 1 if len(img.shape) == 2 else img.shape[2]
    size_bytes = os.path.getsize(path)
    depth = str(img.dtype)

    return {
        "width": w,
        "height": h,
        "channels": channels,
        "size_bytes": size_bytes,
        "dtype": depth,
    }


# -----------------------------
#   COLOR CONVERSIONS
# -----------------------------
def to_grayscale(file_handler: FileHandler):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()

    file_handler.processed_img = cv2.cvtColor(
        file_handler.processed_img, cv2.COLOR_BGR2GRAY
    )
    file_handler.display_image(file_handler.processed_img, file_handler.img_canvas2)


def to_hsv(file_handler: FileHandler):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()

    hsv = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2HSV)
    file_handler.processed_img = hsv
    file_handler.display_image(hsv, file_handler.img_canvas2)


def to_binary(file_handler: FileHandler, thresh=127):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()

    img = file_handler.processed_img
    if len(img.shape) == 3:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    _, binary = cv2.threshold(img, thresh, 255, cv2.THRESH_BINARY)
    file_handler.processed_img = binary
    file_handler.display_image(binary, file_handler.img_canvas2)


# -----------------------------
#   ROTATION
# -----------------------------
def rotate(file_handler: FileHandler, angle=15):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()

    img = file_handler.processed_img
    h, w = img.shape[:2]

    M = cv2.getRotationMatrix2D((w // 2, h // 2), angle, 1.0)
    rotated = cv2.warpAffine(img, M, (w, h))

    file_handler.processed_img = rotated
    file_handler.display_image(rotated, file_handler.img_canvas2)


# -----------------------------
#   SCALING
# -----------------------------
def scale(file_handler: FileHandler, fx=1.2, fy=1.2):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()

    scaled = cv2.resize(file_handler.processed_img, None, fx=fx, fy=fy)
    file_handler.processed_img = scaled
    file_handler.display_image(scaled, file_handler.img_canvas2)


# -----------------------------
#   TRANSLATION
# -----------------------------
def translate(file_handler: FileHandler, tx=30, ty=50):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()

    img = file_handler.processed_img
    h, w = img.shape[:2]

    M = np.float32([[1, 0, tx], [0, 1, ty]])
    shifted = cv2.warpAffine(img, M, (w, h))

    file_handler.processed_img = shifted
    file_handler.display_image(shifted, file_handler.img_canvas2)


# -----------------------------
#   CROP
# -----------------------------
def crop(file_handler: FileHandler, x1=50, y1=50, x2=400, y2=400):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()

    img = file_handler.processed_img
    h, w = img.shape[:2]

    # Ensure boundaries are valid
    x2 = min(x2, w)
    y2 = min(y2, h)

    cropped = img[y1:y2, x1:x2]
    file_handler.processed_img = cropped
    file_handler.display_image(cropped, file_handler.img_canvas2)
