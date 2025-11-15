# utils/file_handler.py
import os
import sys
import cv2
from PIL import Image, ImageTk
from PyQt5.QtWidgets import QApplication, QFileDialog

class FileHandler:
    def __init__(self):
        self.original_img = None        # BGR
        self.processed_img = None       # BGR or grayscale
        self.img_path = None

        self.img_canvas1 = None
        self.img_canvas2 = None

        self.undo_stack = []
        self.redo_stack = []

        # UI element for metadata display (tk.Label or CTkLabel)
        self.metadata_label = None
        self.status_bar = None  # For automatic updates

    # ----------------------------------------------------
    #            LOAD IMAGE USING PyQt DIALOG
    # ----------------------------------------------------
    def upload_image(self):
        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)

        file_path, _ = QFileDialog.getOpenFileName(
            None,
            "Select Image",
            "",
            "Image Files (*.jpg *.jpeg *.png *.bmp *.tif *.tiff)"
        )

        if not file_path:
            return

        img = cv2.imread(file_path)
        if img is None:
            print("Error: failed to read image.")
            return

        self.original_img = img
        self.processed_img = img.copy()
        self.img_path = file_path

        self.undo_stack.clear()
        self.redo_stack.clear()

        self.display_image(self.original_img, self.img_canvas1)
        self.display_image(self.processed_img, self.img_canvas2)

        self.update_metadata(file_path, img)
        self.update_status("Image loaded")

        print("Loaded:", file_path)

    # ----------------------------------------------------
    #           UPDATE METADATA PANEL
    # ----------------------------------------------------
    def update_metadata(self, file_path, img):
        if self.metadata_label is None or img is None:
            return

        try:
            h, w = img.shape[:2]
            ch = 1 if len(img.shape) == 2 else img.shape[2]
            size_kb = os.path.getsize(file_path) / 1024
            bits_per_channel = img.dtype.itemsize * 8

            # Basic modality detection from filename
            modality = "Unknown"
            fname_lower = os.path.basename(file_path).lower()
            if "xray" in fname_lower:
                modality = "X-ray"
            elif "mri" in fname_lower:
                modality = "MRI"
            elif "ct" in fname_lower:
                modality = "CT"

            msg = (
                f"File: {os.path.basename(file_path)} | "
                f"Modality: {modality} | "
                f"Resolution: {w}x{h} | "
                f"Channels: {ch} | "
                f"Depth: {bits_per_channel}-bit | "
                f"Size: {size_kb:.1f} KB"
            )

            try:
                self.metadata_label.configure(text=msg)
            except:
                self.metadata_label.config(text=msg)

        except Exception as e:
            print("Metadata update failed:", e)

    # ----------------------------------------------------
    #            UPDATE STATUS BAR
    # ----------------------------------------------------
    def update_status(self, message):
        if self.status_bar is not None:
            try:
                self.status_bar.config(text=f"Last Operation: {message}")
            except:
                self.status_bar.configure(text=f"Last Operation: {message}")

    # ----------------------------------------------------
    #                 DELETE IMAGE
    # ----------------------------------------------------
    def delete_image(self):
        self.original_img = None
        self.processed_img = None
        self.img_path = None

        if self.img_canvas1:
            try: self.img_canvas1.delete("all")
            except: pass

        if self.img_canvas2:
            try: self.img_canvas2.delete("all")
            except: pass

        if self.metadata_label:
            try:
                self.metadata_label.configure(text="No image loaded")
            except:
                self.metadata_label.config(text="No image loaded")

        self.update_status("Image deleted")

    # ----------------------------------------------------
    #            DISPLAY IMAGE ON Tkinter CANVAS
    # ----------------------------------------------------
    def display_image(self, img, canvas):
        if img is None or canvas is None:
            return

        # Convert BGR → RGB for Tkinter display
        if len(img.shape) == 2:
            rgb = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
        else:
            rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        img_pil = Image.fromarray(rgb)

        try:
            w = canvas.winfo_width()
            h = canvas.winfo_height()
            if w < 20: w = int(canvas["width"])
            if h < 20: h = int(canvas["height"])
        except:
            w, h = 500, 500

        img_pil.thumbnail((w, h), Image.LANCZOS)
        img_tk = ImageTk.PhotoImage(img_pil)

        try:
            canvas.delete("all")
            canvas.create_image(0, 0, anchor="nw", image=img_tk)
            canvas.image = img_tk
        except:
            pass

    # ----------------------------------------------------
    #            SAVE IMAGE (PyQt dialog)
    # ----------------------------------------------------
    def save_image(self):
        if self.processed_img is None:
            print("No image to save.")
            return

        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)

        if not os.path.exists("results"):
            os.makedirs("results")

        default = os.path.join("results", "processed.jpg")

        file_path, _ = QFileDialog.getSaveFileName(
            None,
            "Save Processed Image",
            default,
            "JPEG (*.jpg);;PNG (*.png);;BMP (*.bmp);;TIFF (*.tif *.tiff)"
        )

        if not file_path:
            return

        img = self.processed_img

        try:
            cv2.imwrite(file_path, img)
            print("Saved:", file_path)
            self.update_status(f"Saved: {os.path.basename(file_path)}")
        except Exception as e:
            print("Save failed:", e)
            self.update_status("Save failed")

    # ----------------------------------------------------
    #                   UNDO / REDO
    # ----------------------------------------------------
    def save_undo_state(self):
        if self.processed_img is not None:
            self.undo_stack.append(self.processed_img.copy())
            self.redo_stack.clear()

    def undo_action(self):
        if not self.undo_stack:
            return
        self.redo_stack.append(self.processed_img.copy())
        self.processed_img = self.undo_stack.pop()
        self.display_image(self.processed_img, self.img_canvas2)
        self.update_metadata(self.img_path, self.processed_img)
        self.update_status("Undo")

    def redo_action(self):
        if not self.redo_stack:
            return
        self.undo_stack.append(self.processed_img.copy())
        self.processed_img = self.redo_stack.pop()
        self.display_image(self.processed_img, self.img_canvas2)
        self.update_metadata(self.img_path, self.processed_img)
        self.update_status("Redo")
