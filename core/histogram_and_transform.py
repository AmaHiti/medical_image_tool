# core/histogram_and_transform.py
import cv2
import matplotlib.pyplot as plt
import numpy as np
import os

def save_histograms(file_handler, out_prefix="results/hist"):
    if file_handler.processed_img is None:
        return
    if not os.path.exists("results"):
        os.makedirs("results")
    img = file_handler.processed_img
    if len(img.shape) == 2:
        plt.figure()
        plt.title("Grayscale Histogram")
        plt.hist(img.ravel(), 256, [0,256])
        plt.xlabel("Intensity")
        plt.ylabel("Count")
        plt.savefig(f"{out_prefix}_gray.png")
        plt.close()
    else:
        color = ('b','g','r')
        for i,col in enumerate(color):
            plt.figure()
            plt.title(f"Histogram - {col}")
            plt.hist(img[:,:,i].ravel(),256,[0,256], color=col)
            plt.xlabel("Intensity")
            plt.ylabel("Count")
            plt.savefig(f"{out_prefix}_{col}.png")
            plt.close()
    print("Histograms saved to results/")

def histogram_equalization(file_handler):
    if file_handler.processed_img is None:
        return
    file_handler.save_undo_state()
    img = file_handler.processed_img
    if len(img.shape) == 2:
        eq = cv2.equalizeHist(img)
        file_handler.processed_img = eq
    else:
        yuv = cv2.cvtColor(img, cv2.COLOR_BGR2YUV)
        yuv[:,:,0] = cv2.equalizeHist(yuv[:,:,0])
        file_handler.processed_img = cv2.cvtColor(yuv, cv2.COLOR_YUV2BGR)
    # Save equalized result automatically
    if not os.path.exists("results"):
        os.makedirs("results")
    cv2.imwrite("results/equalized.jpg", file_handler.processed_img)
    file_handler.display_image(file_handler.processed_img, file_handler.img_canvas2)
    print("Equalized image saved to results/equalized.jpg")
