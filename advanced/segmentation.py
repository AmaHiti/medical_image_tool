# advanced/segmentation.py
import cv2
import numpy as np
import os

def threshold_global(file_handler, thresh=128):
    if file_handler.processed_img is None: return
    file_handler.save_undo_state()
    gray = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2GRAY) if len(file_handler.processed_img.shape)>2 else file_handler.processed_img
    _, th = cv2.threshold(gray, thresh, 255, cv2.THRESH_BINARY)
    file_handler.processed_img = th
    file_handler.display_image(th, file_handler.img_canvas2)
    if not os.path.exists("results"): os.makedirs("results")
    cv2.imwrite("results/threshold_global.jpg", th)

def threshold_otsu(file_handler):
    if file_handler.processed_img is None: return
    file_handler.save_undo_state()
    gray = cv2.cvtColor(file_handler.processed_img, cv2.COLOR_BGR2GRAY) if len(file_handler.processed_img.shape)>2 else file_handler.processed_img
    _, th = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    file_handler.processed_img = th
    file_handler.display_image(th, file_handler.img_canvas2)
    cv2.imwrite("results/threshold_otsu.jpg", th)

def watershed_segmentation(file_handler):
    if file_handler.processed_img is None: return
    file_handler.save_undo_state()
    img = file_handler.processed_img.copy()
    if len(img.shape)==3:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    else:
        gray = img
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    # noise removal
    kernel = np.ones((3,3), np.uint8)
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
    sure_bg = cv2.dilate(opening, kernel, iterations=3)
    dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2,5)
    _, sure_fg = cv2.threshold(dist_transform, 0.7*dist_transform.max(), 255, 0)
    sure_fg = np.uint8(sure_fg)
    unknown = cv2.subtract(sure_bg, sure_fg)
    _, markers = cv2.connectedComponents(sure_fg)
    markers = markers + 1
    markers[unknown==255] = 0
    # apply watershed
    if len(img.shape)==2:
        img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    else:
        img_color = img.copy()
    markers = cv2.watershed(img_color, markers)
    img_color[markers == -1] = [255,0,0]
    file_handler.processed_img = img_color
    file_handler.display_image(img_color, file_handler.img_canvas2)
    cv2.imwrite("results/watershed.jpg", img_color)

def region_growing(file_handler, seed=None, threshold=30):
    if file_handler.processed_img is None: return
    file_handler.save_undo_state()
    img = file_handler.processed_img.copy()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if len(img.shape)==3 else img
    h,w = gray.shape
    if seed is None:
        seed = (h//2, w//2)
    visited = np.zeros_like(gray, dtype=np.uint8)
    segmented = np.zeros_like(gray, dtype=np.uint8)
    stack = [seed]
    seed_val = int(gray[seed])
    while stack:
        x,y = stack.pop()
        if visited[x,y]: continue
        visited[x,y] = 1
        if abs(int(gray[x,y]) - seed_val) <= threshold:
            segmented[x,y] = 255
            # 4-neighbors
            if x>0: stack.append((x-1,y))
            if x<h-1: stack.append((x+1,y))
            if y>0: stack.append((x,y-1))
            if y<w-1: stack.append((x,y+1))
    file_handler.processed_img = segmented
    file_handler.display_image(segmented, file_handler.img_canvas2)
    cv2.imwrite("results/region_growing.jpg", segmented)
