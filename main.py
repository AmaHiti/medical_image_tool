# main.py
import tkinter as tk
import customtkinter as ctk
from utils.file_handler import FileHandler
from core import basic_operations, histogram_and_transform
from advanced import noise_reduction, edge_detection, morphology, segmentation
import advanced.frequency_filters as fft
from ui_components.main_ui import MainUI, ScrollableTab
from ui_components.custom_buttons import ActionButton
from ui_components.presets import apply_mri_preset, apply_xray_preset

# ------------------- BASIC TAB -------------------
def add_basic_tab(sidebar_notebook, file_handler):
    tab = ScrollableTab(sidebar_notebook, bg="#1c1c1c")
    sidebar_notebook.add(tab, text="Basics")

    buttons = [
        ("Rotate 15°", lambda: basic_operations.rotate(file_handler, angle=15)),
        ("Scale 1.2x", lambda: basic_operations.scale(file_handler, fx=1.2, fy=1.2)),
        ("Translate", lambda: basic_operations.translate(file_handler, tx=30, ty=50)),
        ("Crop", lambda: basic_operations.crop(file_handler)),
        ("To Grayscale", lambda: basic_operations.to_grayscale(file_handler)),
        ("To HSV", lambda: basic_operations.to_hsv(file_handler)),
        ("To Binary", lambda: basic_operations.to_binary(file_handler, thresh=127)),
    ]

    for text, cmd in buttons:
        ActionButton(
            tab.scrollable_frame, 
            text=text, 
            command=lambda c=cmd, t=text: [c(), file_handler.update_status(t)]
        ).pack(pady=6, fill='x')


# ------------------- ENHANCE / FILTER TAB -------------------
def add_enhance_tab(sidebar_notebook, file_handler, hist_frame):
    tab = ScrollableTab(sidebar_notebook, bg="#1c1c1c")
    sidebar_notebook.add(tab, text="Enhance/Filters")

    sections = [
        ("Medical Enhancements", [
            ("Enhance X-ray (CLAHE)", lambda: histogram_and_transform.apply_clahe(file_handler, update_overlay=True, overlay_frame=hist_frame)),
            ("MRI Noise Reduction (Gaussian)", lambda: noise_reduction.gaussian_blur(file_handler, update_overlay=True, overlay_frame=hist_frame)),
            ("MRI Noise Reduction (Median)", lambda: noise_reduction.median_filter(file_handler, update_overlay=True, overlay_frame=hist_frame)),
            ("Averaging Filter", lambda: noise_reduction.average_filter(file_handler, update_overlay=True, overlay_frame=hist_frame)),
            ("Ultrasound Sharpen", lambda: edge_detection.sharpen(file_handler, update_overlay=True, overlay_frame=hist_frame)),
            ("MRI Preset", lambda: apply_mri_preset(file_handler)),
            ("X-ray Preset", lambda: apply_xray_preset(file_handler)),
        ]),
        ("Generic Operations", [
            ("Histogram Equalization", lambda: histogram_and_transform.histogram_equalization(file_handler)),
            ("Sobel Edges", lambda: edge_detection.sobel_edges(file_handler)),
            ("Laplacian Edges", lambda: edge_detection.laplacian_edges(file_handler)),
            ("Canny Edges", lambda: edge_detection.canny_edges(file_handler)),
        ]),
        ("Frequency Domain Filters (FFT)", [
            ("Ideal LPF", lambda: fft.ideal_low_pass(file_handler)),
            ("Ideal HPF", lambda: fft.ideal_high_pass(file_handler)),
            ("Gaussian LPF", lambda: fft.gaussian_low_pass(file_handler)),
            ("Gaussian HPF", lambda: fft.gaussian_high_pass(file_handler)),
        ]),
        ("Histogram Operations", [
            ("Overlay Histogram", lambda: histogram_and_transform.show_overlay_histogram_tk(hist_frame, file_handler)),
            ("Show Histogram (Popup)", lambda: histogram_and_transform.show_histogram_pyqt(file_handler)),
            ("Save Histograms", lambda: histogram_and_transform.save_histograms(file_handler)),
        ])
    ]

    for section_name, btns in sections:
        lbl = tk.Label(tab.scrollable_frame, text=section_name, font=("Arial", 10, "bold"), bg="#1c1c1c", fg="white")
        lbl.pack(pady=(10,2))
        for text, cmd in btns:
            ActionButton(
                tab.scrollable_frame, 
                text=text, 
                command=lambda c=cmd, t=text: [c(), file_handler.update_status(t)]
            ).pack(pady=6, fill='x')

    tk.Label(tab.scrollable_frame, text="Apply Colormap (Grayscale)", font=("Arial", 10, "bold"), bg="#1c1c1c", fg="white").pack(pady=(10,2))
    colormap_var = tk.StringVar(value="Gray")
    colormap_menu = tk.OptionMenu(
        tab.scrollable_frame, colormap_var, "Gray", "Bone", "Jet", "Hot",
        command=lambda val: [histogram_and_transform.apply_colormap(file_handler, val), file_handler.update_status(f"Colormap: {val}")]
    )
    colormap_menu.pack(pady=6, fill='x')


# ------------------- SEGMENTATION TAB -------------------
def add_segment_tab(sidebar_notebook, file_handler):
    tab = ScrollableTab(sidebar_notebook, bg="#1c1c1c")
    sidebar_notebook.add(tab, text="Segmentation")

    buttons = [
        ("Global Threshold", lambda: segmentation.threshold_global(file_handler)),
        ("Otsu Threshold", lambda: segmentation.threshold_otsu(file_handler)),
        ("Watershed", lambda: segmentation.watershed_segmentation(file_handler)),
        ("Region Growing", lambda: segmentation.region_growing(file_handler)),
        ("Erode", lambda: morphology.erode(file_handler)),
        ("Dilate", lambda: morphology.dilate(file_handler)),
        ("Opening", lambda: morphology.opening(file_handler)),
        ("Closing", lambda: morphology.closing(file_handler)),
    ]

    for text, cmd in buttons:
        ActionButton(
            tab.scrollable_frame, 
            text=text, 
            command=lambda c=cmd, t=text: [c(), file_handler.update_status(t)]
        ).pack(pady=6, fill='x')


# ------------------- MAIN -------------------
if __name__ == "__main__":
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")

    root = tk.Tk()
    root.configure(bg="#1c1c1c")
    file_handler = FileHandler()
    main_ui = MainUI(root, file_handler)

    add_basic_tab(main_ui.sidebar, file_handler)
    add_enhance_tab(main_ui.sidebar, file_handler, main_ui.hist_frame)
    add_segment_tab(main_ui.sidebar, file_handler)

    root.mainloop()
