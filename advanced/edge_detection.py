# advanced/edge_detection.py
import cv2
import numpy as np
import os

def sobel_edges(file_handler, ksize=3):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    gray = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2GRAY) if len(file_handler.processed_img.shape)>2 else file_handler.processed_img
    sobelx = cv2.Sobel(gray, cv2.CV_64F,1,0,ksize=ksize)
    sobely = cv2.Sobel(gray, cv2.CV_64F,0,1,ksize=ksize)
    sobel = cv2.magnitude(sobelx, sobely)
    sobel = cv2.convertScaleAbs(sobel)
    file_handler.processed_img = sobel
    file_handler.display_image(sobel, file_handler.img_canvas2)
    if not os.path.exists("results"):
        os.makedirs("results")
    cv2.imwrite("results/sobel_edges.jpg", sobel)

def laplacian_edges(file_handler):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    gray = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2GRAY) if len(file_handler.processed_img.shape)>2 else file_handler.processed_img
    lap = cv2.Laplacian(gray, cv2.CV_64F)
    lap = cv2.convertScaleAbs(lap)
    file_handler.processed_img = lap
    file_handler.display_image(lap, file_handler.img_canvas2)
    cv2.imwrite("results/laplacian_edges.jpg", lap)

def canny_edges(file_handler, t1=100, t2=200):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    gray = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2GRAY) if len(file_handler.processed_img.shape)>2 else file_handler.processed_img
    edges = cv2.Canny(gray, t1, t2)
    file_handler.processed_img = edges
    file_handler.display_image(edges, file_handler.img_canvas2)
    cv2.imwrite("results/canny_edges.jpg", edges)

def sharpen(file_handler):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    kernel = np.array([[0,-1,0],[-1,5,-1],[0,-1,0]])
    sharp = cv2.filter2D(file_handler.processed_img,-1,kernel)
    file_handler.processed_img = sharp
    file_handler.display_image(sharp, file_handler.img_canvas2)
    cv2.imwrite("results/sharpened.jpg", sharp)
