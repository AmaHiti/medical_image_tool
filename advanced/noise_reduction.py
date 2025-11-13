# advanced/noise_reduction.py
import cv2
from utils.file_handler import FileHandler
import os

def gaussian_blur(file_handler: FileHandler, ksize=(5,5)):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    blurred = cv2.GaussianBlur(file_handler.processed_img, ksize, 0)
    file_handler.processed_img = blurred
    file_handler.display_image(blurred, file_handler.img_canvas2)
    if not os.path.exists("results"):
        os.makedirs("results")
    cv2.imwrite("results/gaussian_blur.jpg", blurred)

def median_filter(file_handler: FileHandler, ksize=5):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    median = cv2.medianBlur(file_handler.processed_img, ksize)
    file_handler.processed_img = median
    file_handler.display_image(median, file_handler.img_canvas2)
    cv2.imwrite("results/median_blur.jpg", median)

def average_filter(file_handler: FileHandler, ksize=(5,5)):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    avg = cv2.blur(file_handler.processed_img, ksize)
    file_handler.processed_img = avg
    file_handler.display_image(avg, file_handler.img_canvas2)
    cv2.imwrite("results/average_blur.jpg", avg)
