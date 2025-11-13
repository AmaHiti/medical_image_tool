# core/basic_operations.py
import cv2
import numpy as np
from utils.file_handler import FileHandler
from utils.file_handler import os
from PIL import Image, ImageEnhance
import matplotlib.pyplot as plt

def image_metadata(path):
    """Return basic metadata for a file path."""
    img = cv2.imread(path)
    if img is None:
        return {}
    h, w = img.shape[:2]
    channels = 1 if len(img.shape) == 2 else img.shape[2]
    size_bytes = os.path.getsize(path)
    depth = img.dtype
    return {"width": w, "height": h, "channels": channels, "size_bytes": size_bytes, "dtype": str(depth)}

def to_grayscale(file_handler: FileHandler):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    file_handler.processed_img = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2GRAY)
    file_handler.display_image(file_handler.processed_img, file_handler.img_canvas2)

def to_hsv(file_handler: FileHandler):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    file_handler.processed_img = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2HSV)
    file_handler.display_image(file_handler.processed_img, file_handler.img_canvas2)

def to_binary(file_handler: FileHandler, thresh=127):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    gray = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2GRAY) if len(file_handler.processed_img.shape) == 3 else file_handler.processed_img
    _, binary = cv2.threshold(gray, thresh, 255, cv2.THRESH_BINARY)
    file_handler.processed_img = binary
    file_handler.display_image(file_handler.processed_img, file_handler.img_canvas2)

def rotate(file_handler: FileHandler, angle=15):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    (h, w) = file_handler.processed_img.shape[:2]
    M = cv2.getRotationMatrix2D((w // 2, h // 2), angle, 1.0)
    rotated = cv2.warpAffine(file_handler.processed_img, M, (w, h))
    file_handler.processed_img = rotated
    file_handler.display_image(file_handler.processed_img, file_handler.img_canvas2)

def scale(file_handler: FileHandler, fx=1.2, fy=1.2):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    scaled = cv2.resize(file_handler.processed_img, None, fx=fx, fy=fy)
    file_handler.processed_img = scaled
    file_handler.display_image(file_handler.processed_img, file_handler.img_canvas2)

def translate(file_handler: FileHandler, tx=30, ty=50):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    (h, w) = file_handler.processed_img.shape[:2]
    M = np.float32([[1, 0, tx], [0, 1, ty]])
    translated = cv2.warpAffine(file_handler.processed_img, M, (w, h))
    file_handler.processed_img = translated
    file_handler.display_image(file_handler.processed_img, file_handler.img_canvas2)

def crop(file_handler: FileHandler, x1=50, y1=50, x2=400, y2=400):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    h, w = file_handler.processed_img.shape[:2]
    x2 = min(x2, w)
    y2 = min(y2, h)
    cropped = file_handler.processed_img[y1:y2, x1:x2]
    file_handler.processed_img = cropped
    file_handler.display_image(file_handler.processed_img, file_handler.img_canvas2)
