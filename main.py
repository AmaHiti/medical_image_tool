# main.py
import tkinter as tk
import customtkinter as ctk
from utils.file_handler import FileHandler
from core import basic_operations, histogram_and_transform
from advanced import noise_reduction, edge_detection, morphology, segmentation
import advanced.frequency_filters as fft
from ui_components.main_ui import MainUI, ScrollableTab
from ui_components.custom_buttons import ActionButton

# ------------------- BASIC TAB -------------------
def add_basic_tab(sidebar_notebook, file_handler):
    tab = ScrollableTab(sidebar_notebook, bg="#1c1c1c")
    sidebar_notebook.add(tab, text="Basics")

    ActionButton(tab.scrollable_frame, text="Rotate 15°", command=lambda: basic_operations.rotate(file_handler, angle=15)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Scale 1.2x", command=lambda: basic_operations.scale(file_handler, fx=1.2, fy=1.2)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Translate", command=lambda: basic_operations.translate(file_handler, tx=30, ty=50)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Crop", command=lambda: basic_operations.crop(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="To Grayscale", command=lambda: basic_operations.to_grayscale(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="To HSV", command=lambda: basic_operations.to_hsv(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="To Binary", command=lambda: basic_operations.to_binary(file_handler, thresh=127)).pack(pady=6)

# ------------------- ENHANCE / FILTER TAB -------------------
def add_enhance_tab(sidebar_notebook, file_handler, hist_frame):
    tab = ScrollableTab(sidebar_notebook, bg="#1c1c1c")
    sidebar_notebook.add(tab, text="Enhance/Filters")

    lbl_med = tk.Label(tab.scrollable_frame, text="Medical Enhancements", font=("Arial", 10, "bold"), bg="#1c1c1c", fg="white")
    lbl_med.pack(pady=(10,2))

    ActionButton(tab.scrollable_frame, text="Enhance X-ray (CLAHE)", command=lambda: histogram_and_transform.apply_clahe(file_handler, update_overlay=True, overlay_frame=hist_frame)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="MRI Noise Reduction (Gaussian)", command=lambda: noise_reduction.gaussian_blur(file_handler, update_overlay=True, overlay_frame=hist_frame)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="MRI Noise Reduction (Median)", command=lambda: noise_reduction.median_filter(file_handler, update_overlay=True, overlay_frame=hist_frame)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Averaging Filter", command=lambda: noise_reduction.average_filter(file_handler, update_overlay=True, overlay_frame=hist_frame)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Ultrasound Sharpen", command=lambda: edge_detection.sharpen(file_handler, update_overlay=True, overlay_frame=hist_frame)).pack(pady=6)

    lbl_gen = tk.Label(tab.scrollable_frame, text="Generic Operations", font=("Arial", 10, "bold"), bg="#1c1c1c", fg="white")
    lbl_gen.pack(pady=(10,2))

    ActionButton(tab.scrollable_frame, text="Histogram Equalization", command=lambda: histogram_and_transform.histogram_equalization(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Sobel Edges", command=lambda: edge_detection.sobel_edges(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Laplacian Edges", command=lambda: edge_detection.laplacian_edges(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Canny Edges", command=lambda: edge_detection.canny_edges(file_handler)).pack(pady=6)

    lbl_fft = tk.Label(tab.scrollable_frame, text="Frequency Domain Filters (FFT)", font=("Arial", 10, "bold"), bg="#1c1c1c", fg="white")
    lbl_fft.pack(pady=(10,2))
    ActionButton(tab.scrollable_frame, text="Ideal LPF", command=lambda: fft.ideal_low_pass(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Ideal HPF", command=lambda: fft.ideal_high_pass(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Gaussian LPF", command=lambda: fft.gaussian_low_pass(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Gaussian HPF", command=lambda: fft.gaussian_high_pass(file_handler)).pack(pady=6)

    lbl_hist = tk.Label(tab.scrollable_frame, text="Histogram Operations", font=("Arial", 10, "bold"), bg="#1c1c1c", fg="white")
    lbl_hist.pack(pady=(10,2))
    ActionButton(tab.scrollable_frame, text="Overlay Histogram", command=lambda: histogram_and_transform.show_overlay_histogram_tk(hist_frame, file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Show Histogram (Popup)", command=lambda: histogram_and_transform.show_histogram_pyqt(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Save Histograms", command=lambda: histogram_and_transform.save_histograms(file_handler)).pack(pady=6)

    tk.Label(tab.scrollable_frame, text="Apply Colormap (Grayscale)", font=("Arial", 10, "bold"), bg="#1c1c1c", fg="white").pack(pady=(10,2))
    colormap_var = tk.StringVar(value="Gray")
    colormap_menu = tk.OptionMenu(tab.scrollable_frame, colormap_var, "Gray", "Bone", "Jet", "Hot", command=lambda val: histogram_and_transform.apply_colormap(file_handler, val))
    colormap_menu.pack(pady=6)

# ------------------- SEGMENTATION TAB -------------------
def add_segment_tab(sidebar_notebook, file_handler):
    tab = ScrollableTab(sidebar_notebook, bg="#1c1c1c")
    sidebar_notebook.add(tab, text="Segmentation")

    ActionButton(tab.scrollable_frame, text="Global Threshold", command=lambda: segmentation.threshold_global(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Otsu Threshold", command=lambda: segmentation.threshold_otsu(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Watershed", command=lambda: segmentation.watershed_segmentation(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Region Growing", command=lambda: segmentation.region_growing(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Erode", command=lambda: morphology.erode(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Dilate", command=lambda: morphology.dilate(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Opening", command=lambda: morphology.opening(file_handler)).pack(pady=6)
    ActionButton(tab.scrollable_frame, text="Closing", command=lambda: morphology.closing(file_handler)).pack(pady=6)

# ------------------- MAIN -------------------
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
