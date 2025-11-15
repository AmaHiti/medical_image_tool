# main.py
import tkinter as tk
import customtkinter as ctk
from utils.file_handler import FileHandler
from core import basic_operations, histogram_and_transform
from advanced import noise_reduction, edge_detection, morphology, segmentation
import advanced.frequency_filters as fft
from ui_components.main_ui import MainUI
from ui_components.custom_buttons import ActionButton

def add_basic_tab(sidebar, file_handler):
    tab = tk.Frame(sidebar)
    sidebar.add(tab, text="Basics")
    ActionButton(tab, text="Rotate 15°", command=lambda: basic_operations.rotate(file_handler, angle=15)).pack(pady=6)
    ActionButton(tab, text="Scale 1.2x", command=lambda: basic_operations.scale(file_handler, fx=1.2, fy=1.2)).pack(pady=6)
    ActionButton(tab, text="Translate", command=lambda: basic_operations.translate(file_handler, tx=30, ty=50)).pack(pady=6)
    ActionButton(tab, text="Crop", command=lambda: basic_operations.crop(file_handler)).pack(pady=6)
    ActionButton(tab, text="To Grayscale", command=lambda: basic_operations.to_grayscale(file_handler)).pack(pady=6)
    ActionButton(tab, text="To HSV", command=lambda: basic_operations.to_hsv(file_handler)).pack(pady=6)
    ActionButton(tab, text="To Binary", command=lambda: basic_operations.to_binary(file_handler, thresh=127)).pack(pady=6)

def add_enhance_tab(sidebar, file_handler, hist_frame):
    tab = tk.Frame(sidebar)
    sidebar.add(tab, text="Enhance/Filters")

    # --- Medical Enhancements ---
    lbl_med = tk.Label(tab, text="Medical Enhancements", font=("Arial", 10, "bold"))
    lbl_med.pack(pady=(10,2))

    ActionButton(tab, text="Enhance X-ray (CLAHE)", command=lambda: histogram_and_transform.apply_clahe(file_handler, update_overlay=True, overlay_frame=hist_frame)).pack(pady=6)
    ActionButton(tab, text="MRI Noise Reduction (Gaussian)", command=lambda: noise_reduction.gaussian_blur(file_handler, update_overlay=True, overlay_frame=hist_frame)).pack(pady=6)
    ActionButton(tab, text="MRI Noise Reduction (Median)", command=lambda: noise_reduction.median_filter(file_handler, update_overlay=True, overlay_frame=hist_frame)).pack(pady=6)
    ActionButton(tab, text="Averaging Filter", command=lambda: noise_reduction.average_filter(file_handler, update_overlay=True, overlay_frame=hist_frame)).pack(pady=6)
    ActionButton(tab, text="Ultrasound Sharpen", command=lambda: edge_detection.sharpen(file_handler, update_overlay=True, overlay_frame=hist_frame)).pack(pady=6)

    # --- Generic Operations ---
    lbl_gen = tk.Label(tab, text="Generic Operations", font=("Arial", 10, "bold"))
    lbl_gen.pack(pady=(10,2))

    ActionButton(tab, text="Histogram Equalization", command=lambda: histogram_and_transform.histogram_equalization(file_handler)).pack(pady=6)
    ActionButton(tab, text="Sobel Edges", command=lambda: edge_detection.sobel_edges(file_handler)).pack(pady=6)
    ActionButton(tab, text="Laplacian Edges", command=lambda: edge_detection.laplacian_edges(file_handler)).pack(pady=6)
    ActionButton(tab, text="Canny Edges", command=lambda: edge_detection.canny_edges(file_handler)).pack(pady=6)

    # --- FFT Filters ---
    lbl_fft = tk.Label(tab, text="Frequency Domain Filters (FFT)", font=("Arial", 10, "bold"))
    lbl_fft.pack(pady=(10,2))
    ActionButton(tab, text="Ideal LPF", command=lambda: fft.ideal_low_pass(file_handler)).pack(pady=6)
    ActionButton(tab, text="Ideal HPF", command=lambda: fft.ideal_high_pass(file_handler)).pack(pady=6)
    ActionButton(tab, text="Gaussian LPF", command=lambda: fft.gaussian_low_pass(file_handler)).pack(pady=6)
    ActionButton(tab, text="Gaussian HPF", command=lambda: fft.gaussian_high_pass(file_handler)).pack(pady=6)

    # --- Histogram Buttons ---
    lbl_hist = tk.Label(tab, text="Histogram Operations", font=("Arial", 10, "bold"))
    lbl_hist.pack(pady=(10,2))
    ActionButton(tab, text="Overlay Histogram", command=lambda: histogram_and_transform.show_overlay_histogram_tk(hist_frame, file_handler)).pack(pady=6)
    ActionButton(tab, text="Show Histogram (Popup)", command=lambda: histogram_and_transform.show_histogram_pyqt(file_handler)).pack(pady=6)
    ActionButton(tab, text="Save Histograms", command=lambda: histogram_and_transform.save_histograms(file_handler)).pack(pady=6)

    # --- Colormap Dropdown for Grayscale ---
    tk.Label(tab, text="Apply Colormap (Grayscale)", font=("Arial", 10, "bold")).pack(pady=(10,2))
    colormap_var = tk.StringVar(value="Gray")
    colormap_menu = tk.OptionMenu(tab, colormap_var, "Gray", "Bone", "Jet", "Hot", command=lambda val: histogram_and_transform.apply_colormap(file_handler, val))
    colormap_menu.pack(pady=6)

def add_segment_tab(sidebar, file_handler):
    tab = tk.Frame(sidebar)
    sidebar.add(tab, text="Segmentation")
    ActionButton(tab, text="Global Threshold", command=lambda: segmentation.threshold_global(file_handler)).pack(pady=6)
    ActionButton(tab, text="Otsu Threshold", command=lambda: segmentation.threshold_otsu(file_handler)).pack(pady=6)
    ActionButton(tab, text="Watershed", command=lambda: segmentation.watershed_segmentation(file_handler)).pack(pady=6)
    ActionButton(tab, text="Region Growing", command=lambda: segmentation.region_growing(file_handler)).pack(pady=6)
    ActionButton(tab, text="Erode", command=lambda: morphology.erode(file_handler)).pack(pady=6)
    ActionButton(tab, text="Dilate", command=lambda: morphology.dilate(file_handler)).pack(pady=6)
    ActionButton(tab, text="Opening", command=lambda: morphology.opening(file_handler)).pack(pady=6)
    ActionButton(tab, text="Closing", command=lambda: morphology.closing(file_handler)).pack(pady=6)

if __name__ == "__main__":
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")

    root = tk.Tk()
    file_handler = FileHandler()
    main_ui = MainUI(root, file_handler)

    add_basic_tab(main_ui.sidebar, file_handler)
    add_enhance_tab(main_ui.sidebar, file_handler, main_ui.hist_frame)
    add_segment_tab(main_ui.sidebar, file_handler)

    root.mainloop()
