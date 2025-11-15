# main.py
import tkinter as tk
import customtkinter as ctk
from utils.file_handler import FileHandler
from core import basic_operations, histogram_and_transform
from advanced import noise_reduction, edge_detection, morphology, segmentation
from ui_components.main_ui import MainUI
from ui_components.custom_buttons import ActionButton

def add_basic_tab(sidebar, file_handler):
    tab = tk.Frame(sidebar)
    sidebar.add(tab, text="Basics")
    # Basic operation buttons
    btn_rotate = ActionButton(tab, text="Rotate 15°", command=lambda: basic_operations.rotate(file_handler, angle=15))
    btn_rotate.pack(pady=6, padx=10)
    btn_scale = ActionButton(tab, text="Scale 1.2x", command=lambda: basic_operations.scale(file_handler, fx=1.2, fy=1.2))
    btn_scale.pack(pady=6, padx=10)
    btn_translate = ActionButton(tab, text="Translate", command=lambda: basic_operations.translate(file_handler, tx=30, ty=50))
    btn_translate.pack(pady=6, padx=10)
    btn_crop = ActionButton(tab, text="Crop", command=lambda: basic_operations.crop(file_handler))
    btn_crop.pack(pady=6, padx=10)
    btn_gray = ActionButton(tab, text="To Grayscale", command=lambda: basic_operations.to_grayscale(file_handler))
    btn_gray.pack(pady=6, padx=10)
    btn_hsv = ActionButton(tab, text="To HSV", command=lambda: basic_operations.to_hsv(file_handler))
    btn_hsv.pack(pady=6, padx=10)
    btn_binary = ActionButton(tab, text="To Binary", command=lambda: basic_operations.to_binary(file_handler, thresh=127))
    btn_binary.pack(pady=6, padx=10)

def add_enhance_tab(sidebar, file_handler):
    tab = tk.Frame(sidebar)
    sidebar.add(tab, text="Enhance/Filters")

    # Noise reduction
    ActionButton(tab, text="Gaussian Blur", 
                 command=lambda: noise_reduction.gaussian_blur(file_handler)).pack(pady=6)
    ActionButton(tab, text="Median Filter", 
                 command=lambda: noise_reduction.median_filter(file_handler)).pack(pady=6)
    ActionButton(tab, text="Average Filter", 
                 command=lambda: noise_reduction.average_filter(file_handler)).pack(pady=6)

    # Edges & sharpening
    ActionButton(tab, text="Sobel Edges", 
                 command=lambda: edge_detection.sobel_edges(file_handler)).pack(pady=6)
    ActionButton(tab, text="Laplacian Edges", 
                 command=lambda: edge_detection.laplacian_edges(file_handler)).pack(pady=6)
    ActionButton(tab, text="Canny Edges", 
                 command=lambda: edge_detection.canny_edges(file_handler)).pack(pady=6)
    ActionButton(tab, text="Sharpen", 
                 command=lambda: edge_detection.sharpen(file_handler)).pack(pady=6)

    # Histogram operations
    ActionButton(tab, text="Histogram Equalization",
             command=lambda: histogram_and_transform.histogram_equalization(file_handler)).pack(pady=6)


    # NEW BUTTON — Show Live Histogram Popup (PyQt Window)
    #ActionButton(tab, text="Show Histogram", 
                 #command=lambda: histogram_and_transform.show_histogram_window(file_handler)).pack(pady=6)
    
    ActionButton(tab, text="Show Histogram",
             command=lambda: histogram_and_transform.show_histogram_pyqt(file_handler)).pack(pady=6)
                 

    ActionButton(tab, text="Save Histograms",
             command=lambda: histogram_and_transform.save_histograms(file_handler)).pack(pady=6)

def add_segment_tab(sidebar, file_handler):
    tab = tk.Frame(sidebar)
    sidebar.add(tab, text="Segmentation")
    ActionButton(tab, text="Global Threshold", command=lambda: segmentation.threshold_global(file_handler)).pack(pady=6)
    ActionButton(tab, text="Otsu Threshold", command=lambda: segmentation.threshold_otsu(file_handler)).pack(pady=6)
    ActionButton(tab, text="Watershed", command=lambda: segmentation.watershed_segmentation(file_handler)).pack(pady=6)
    ActionButton(tab, text="Region Growing", command=lambda: segmentation.region_growing(file_handler)).pack(pady=6)
    # Morphology group
    ActionButton(tab, text="Erode", command=lambda: morphology.erode(file_handler)).pack(pady=6)
    ActionButton(tab, text="Dilate", command=lambda: morphology.dilate(file_handler)).pack(pady=6)
    ActionButton(tab, text="Opening", command=lambda: morphology.opening(file_handler)).pack(pady=6)
    ActionButton(tab, text="Closing", command=lambda: morphology.closing(file_handler)).pack(pady=6)

if __name__ == "__main__":
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")

    root = tk.Tk()
    root.withdraw()  # temporarily hide while building
    file_handler = FileHandler()
    root.deiconify()
    # build UI
    main_ui = MainUI(root, file_handler)
    add_basic_tab(main_ui.sidebar, file_handler)
    add_enhance_tab(main_ui.sidebar, file_handler)
    add_segment_tab(main_ui.sidebar, file_handler)

    root.mainloop()
