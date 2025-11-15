# core/histogram_and_transform.py
import os
import cv2
import sys
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ---------------- PyQt5 imports for safe histogram popups ------------------
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas

# Prevent PyQt windows from being garbage collected
_hist_windows = []

# ===========================================================================
# 1. HISTOGRAM EQUALIZATION
# ===========================================================================
def histogram_equalization(file_handler):
    if file_handler.processed_img is None:
        print("No image loaded")
        return

    file_handler.save_undo_state()
    img = file_handler.processed_img

    if len(img.shape) == 2:  # Grayscale
        eq = cv2.equalizeHist(img)
        file_handler.processed_img = eq
    else:                   # Color
        yuv = cv2.cvtColor(img, cv2.COLOR_BGR2YUV)
        yuv[:, :, 0] = cv2.equalizeHist(yuv[:, :, 0])
        eq = cv2.cvtColor(yuv, cv2.COLOR_YUV2BGR)
        file_handler.processed_img = eq

    # Save output
    os.makedirs("results", exist_ok=True)
    save_path = "results/equalized.jpg"
    cv2.imwrite(save_path, file_handler.processed_img)

    try:
        file_handler.display_image(file_handler.processed_img, file_handler.img_canvas2)
    except:
        pass

    print(f"Histogram equalized → saved to {save_path}")

# ===========================================================================
# 2. CLAHE
# ===========================================================================
def apply_clahe(file_handler, clip_limit=2.0, tile_grid_size=(8,8), 
                update_overlay=False, overlay_frame=None):
    if file_handler.processed_img is None:
        print("No image loaded for CLAHE")
        return

    file_handler.save_undo_state()
    img = file_handler.processed_img

    if len(img.shape) == 2:
        clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=tile_grid_size)
        processed = clahe.apply(img)
    else:
        yuv = cv2.cvtColor(img, cv2.COLOR_BGR2YUV)
        clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=tile_grid_size)
        yuv[:, :, 0] = clahe.apply(yuv[:, :, 0])
        processed = cv2.cvtColor(yuv, cv2.COLOR_YUV2BGR)

    file_handler.processed_img = processed

    try:
        file_handler.display_image(processed, file_handler.img_canvas2)
    except:
        pass

    os.makedirs("results", exist_ok=True)
    save_path = "results/clahe_result.jpg"
    cv2.imwrite(save_path, processed)
    print(f"CLAHE applied → saved to {save_path}")

    if update_overlay and overlay_frame:
        show_overlay_histogram_tk(overlay_frame, file_handler)

# ===========================================================================
# 3. EMBEDDED OVERLAY HISTOGRAM (TKINTER)
# ===========================================================================
def show_overlay_histogram_tk(frame, file_handler):
    if file_handler.original_img is None or file_handler.processed_img is None:
        print("Load an image and apply processing first")
        return

    img_orig = file_handler.original_img
    img_proc = file_handler.processed_img

    fig, ax = plt.subplots(figsize=(5,3))

    if len(img_orig.shape) == 2:
        ax.hist(img_orig.ravel(), bins=256, range=(0,256),
                color='gray', alpha=0.5, label='Original')
        ax.hist(img_proc.ravel(), bins=256, range=(0,256),
                color='black', alpha=0.5, label='Processed')
        ax.set_title("Grayscale Overlay Histogram")

    else:
        colors = ('b','g','r')
        labels = ('Blue','Green','Red')
        for i, col in enumerate(colors):
            ax.hist(img_orig[:,:,i].ravel(), bins=256, range=(0,256),
                    color=col, alpha=0.4, label=f'Orig {labels[i]}')
            ax.hist(img_proc[:,:,i].ravel(), bins=256, range=(0,256),
                    color=col, alpha=0.2, label=f'Proc {labels[i]}')

        ax.set_title("RGB Overlay Histogram")

    ax.set_xlabel("Pixel Intensity")
    ax.set_ylabel("Frequency")
    ax.legend()
    fig.tight_layout()

    # Clear previous histogram display
    for widget in frame.winfo_children():
        widget.destroy()

    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill='both', expand=True)

# ===========================================================================
# 4. APPLY COLORMAP (FOR GRAYSCALE IMAGES)
# ===========================================================================
def apply_colormap(file_handler, cmap_name):
    if file_handler.processed_img is None:
        print("No image loaded")
        return
    
    img = file_handler.processed_img

    if len(img.shape) != 2:
        print("Colormap only applies to grayscale images")
        return

    cmap_dict = {
        "Gray": cv2.COLORMAP_GRAY,
        "Bone": cv2.COLORMAP_BONE,
        "Jet": cv2.COLORMAP_JET,
        "Hot": cv2.COLORMAP_HOT
    }

    cmap = cmap_dict.get(cmap_name, cv2.COLORMAP_GRAY)
    img_colored = cv2.applyColorMap(img, cmap)

    file_handler.display_image(img_colored, file_handler.img_canvas2)

# ===========================================================================
# 5. SAVE HISTOGRAMS
# ===========================================================================
def save_histograms(file_handler, out_prefix="results/hist"):
    if file_handler.processed_img is None:
        print("No image loaded.")
        return

    img = file_handler.processed_img
    os.makedirs("results", exist_ok=True)

    if len(img.shape) == 2:
        plt.figure(figsize=(6,3))
        plt.hist(img.ravel(), bins=256, range=(0,256), color="black")
        save_path = f"{out_prefix}_gray.png"
        plt.savefig(save_path, bbox_inches="tight")
        plt.close()
        print(f"Saved → {save_path}")
        return

    colors = ("b","g","r")
    for i, col in enumerate(colors):
        plt.figure(figsize=(6,3))
        plt.hist(img[:,:,i].ravel(), bins=256, range=(0,256), color=col)
        save_path = f"{out_prefix}_{col}.png"
        plt.savefig(save_path, bbox_inches="tight")
        plt.close()
        print(f"Saved → {save_path}")

    print("All histograms saved to results/")

# ===========================================================================
# 6. POP-UP HISTOGRAM USING PYQT5  (NO TKINTER CRASHES!)
# ===========================================================================
def show_histogram_pyqt(file_handler):
    """
    Shows histogram using PyQt5 popup window.
    Safe for macOS (no Tkinter crash).
    """

    if file_handler.processed_img is None:
        print("No image loaded")
        return

    img = file_handler.processed_img

    # Create QApplication if not running
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)

    # Build window
    hist_window = QWidget()
    hist_window.setWindowTitle("Histogram Popup (PyQt5)")
    hist_window.setMinimumSize(600, 400)

    layout = QVBoxLayout()
    hist_window.setLayout(layout)

    # Matplotlib figure
    fig, ax = plt.subplots(figsize=(6,4))

    if len(img.shape) == 2:
        ax.hist(img.ravel(), bins=256, range=(0,256), color='black')
        ax.set_title("Grayscale Histogram")
    else:
        colors = ('b','g','r')
        labels = ('Blue','Green','Red')
        for i, col in enumerate(colors):
            ax.hist(img[:,:,i].ravel(), bins=256, range=(0,256),
                    color=col, alpha=0.7, label=labels[i])
        ax.set_title("RGB Histogram")
        ax.legend()

    ax.set_xlabel("Pixel Intensity")
    ax.set_ylabel("Frequency")
    fig.tight_layout()

    canvas = FigureCanvas(fig)
    layout.addWidget(canvas)
    canvas.draw()

    hist_window.show()

    _hist_windows.append(hist_window)  # prevent window auto-close
    app.processEvents()
