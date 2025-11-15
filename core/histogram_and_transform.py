# core/histogram_and_transform.py
import os
import cv2
import matplotlib.pyplot as plt
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas

# -------------------------------------------------------
# Global list to prevent PyQt windows from being garbage collected
# -------------------------------------------------------
_hist_windows = []

# -------------------------------------------------------
# Show histogram in a PyQt5 popup
# -------------------------------------------------------
def show_histogram_pyqt(file_handler):
    """
    Display the histogram of the current processed image in a persistent PyQt5 popup.
    """
    if file_handler.processed_img is None:
        print("No image loaded for histogram")
        return

    img = file_handler.processed_img

    # Ensure QApplication exists
    app = QApplication.instance()
    if app is None:
        app = QApplication([])

    # Create a PyQt5 popup window
    hist_window = QWidget()
    hist_window.setWindowTitle("Image Histogram")
    hist_window.setMinimumSize(600, 400)
    layout = QVBoxLayout()
    hist_window.setLayout(layout)

    # Create Matplotlib figure
    fig, ax = plt.subplots(figsize=(6, 4))

    if len(img.shape) == 2:
        # Grayscale
        ax.hist(img.ravel(), bins=256, range=(0, 256), color='black')
        ax.set_title("Grayscale Histogram")
    else:
        # RGB channels
        colors = ('b', 'g', 'r')
        labels = ('Blue', 'Green', 'Red')
        for i, col in enumerate(colors):
            ax.hist(img[:, :, i].ravel(), bins=256, range=(0, 256), alpha=0.5, color=col, label=labels[i])
        ax.set_title("RGB Histogram")
        ax.legend()

    ax.set_xlabel("Pixel Intensity")
    ax.set_ylabel("Frequency")

    # Embed figure in PyQt window
    canvas = FigureCanvas(fig)
    layout.addWidget(canvas)
    canvas.draw()

    # Show window
    hist_window.show()

    # Prevent garbage collection
    _hist_windows.append(hist_window)

    # Process events so the window appears while Tkinter is running
    app.processEvents()


# -------------------------------------------------------
# Save histogram images to results folder
# -------------------------------------------------------
def save_histograms(file_handler, out_prefix="results/hist"):
    """
    Save histogram images (grayscale or RGB) to results folder.
    """
    if file_handler.processed_img is None:
        print("No image loaded.")
        return

    img = file_handler.processed_img

    if not os.path.exists("results"):
        os.makedirs("results")

    # Grayscale
    if len(img.shape) == 2:
        plt.figure(figsize=(6, 3))
        plt.hist(img.ravel(), bins=256, range=(0, 256), color="black")
        plt.title("Grayscale Histogram")
        plt.xlabel("Pixel Intensity")
        plt.ylabel("Frequency")
        save_path = f"{out_prefix}_gray.png"
        plt.savefig(save_path, bbox_inches="tight")
        plt.close()
        print(f"Saved → {save_path}")
        return

    # RGB channels
    colors = ("b", "g", "r")
    labels = ("Blue", "Green", "Red")
    for i, col in enumerate(colors):
        plt.figure(figsize=(6, 3))
        plt.hist(img[:, :, i].ravel(), bins=256, range=(0, 256), color=col)
        plt.title(f"{labels[i]} Histogram")
        plt.xlabel("Pixel Intensity")
        plt.ylabel("Frequency")
        save_path = f"{out_prefix}_{col}.png"
        plt.savefig(save_path, bbox_inches="tight")
        plt.close()
        print(f"Saved → {save_path}")

    print("All histograms saved to results/")


# -------------------------------------------------------
# Histogram Equalization (Gray + Color)
# -------------------------------------------------------
def histogram_equalization(file_handler):
    """
    Apply global histogram equalization and update processed image.
    """
    if file_handler.processed_img is None:
        print("No image loaded.")
        return

    file_handler.save_undo_state()
    img = file_handler.processed_img

    if len(img.shape) == 2:
        # grayscale
        eq = cv2.equalizeHist(img)
        file_handler.processed_img = eq
    else:
        # color: convert to YUV, equalize Y channel, convert back
        yuv = cv2.cvtColor(img, cv2.COLOR_BGR2YUV)
        yuv[:, :, 0] = cv2.equalizeHist(yuv[:, :, 0])
        eq = cv2.cvtColor(yuv, cv2.COLOR_YUV2BGR)
        file_handler.processed_img = eq

    # Save equalized image
    if not os.path.exists("results"):
        os.makedirs("results")

    save_path = "results/equalized.jpg"
    cv2.imwrite(save_path, file_handler.processed_img)

    # Update Tkinter display if canvas exists
    try:
        file_handler.display_image(file_handler.processed_img, file_handler.img_canvas2)
    except Exception:
        pass

    print(f"Equalized image saved → {save_path}")
