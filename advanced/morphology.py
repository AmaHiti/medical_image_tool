# advanced/morphology.py
import cv2
import numpy as np
import os

def erode(file_handler, k=(3,3), iterations=1):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    gray = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2GRAY) if len(file_handler.processed_img.shape)>2 else file_handler.processed_img
    kernel = np.ones(k, np.uint8)
    eroded = cv2.erode(gray, kernel, iterations=iterations)
    file_handler.processed_img = eroded
    file_handler.display_image(eroded, file_handler.img_canvas2)
    if not os.path.exists("results"): os.makedirs("results")
    cv2.imwrite("results/eroded.jpg", eroded)

def dilate(file_handler, k=(3,3), iterations=1):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    gray = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2GRAY) if len(file_handler.processed_img.shape)>2 else file_handler.processed_img
    kernel = np.ones(k, np.uint8)
    dilated = cv2.dilate(gray, kernel, iterations=iterations)
    file_handler.processed_img = dilated
    file_handler.display_image(dilated, file_handler.img_canvas2)
    cv2.imwrite("results/dilated.jpg", dilated)

def opening(file_handler, k=(3,3)):
    if file_handler.processed_img is None: return
    file_handler.save_undo_state()
    gray = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2GRAY) if len(file_handler.processed_img.shape)>2 else file_handler.processed_img
    kernel = np.ones(k, np.uint8)
    opened = cv2.morphologyEx(gray, cv2.MORPH_OPEN, kernel)
    file_handler.processed_img = opened
    file_handler.display_image(opened, file_handler.img_canvas2)
    cv2.imwrite("results/opening.jpg", opened)

def closing(file_handler, k=(3,3)):
    if file_handler.processed_img is None: return
    file_handler.save_undo_state()
    gray = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2GRAY) if len(file_handler.processed_img.shape)>2 else file_handler.processed_img
    kernel = np.ones(k, np.uint8)
    closed = cv2.morphologyEx(gray, cv2.MORPH_CLOSE, kernel)
    file_handler.processed_img = closed
    file_handler.display_image(closed, file_handler.img_canvas2)
    cv2.imwrite("results/closing.jpg", closed)
