# utils/file_handler.py
import os
import sys
import cv2
from PIL import Image, ImageTk
from PyQt5.QtWidgets import QApplication, QFileDialog

class FileHandler:
    def __init__(self):
        self.original_img = None        # OpenCV BGR image
        self.processed_img = None       # OpenCV BGR or single-channel image
        self.img_path = None
        self.img_canvas1 = None
        self.img_canvas2 = None
        self.undo_stack = []
        self.redo_stack = []

    def upload_image(self):
        # Create minimal QApplication if not already existing
        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)

        file_path, _ = QFileDialog.getOpenFileName(
            None,
            "Select image",
            "",
            "Image files (*.jpg *.jpeg *.png *.bmp *.tif *.tiff)"
        )

        if file_path:
            img = cv2.imread(file_path)
            if img is None:
                print("Failed to load image.")
                return
            self.original_img = img
            self.processed_img = img.copy()
            self.img_path = file_path
            self.undo_stack.clear()
            self.redo_stack.clear()
            self.display_image(self.original_img, self.img_canvas1)
            self.display_image(self.processed_img, self.img_canvas2)
            print("Loaded:", file_path)

    def delete_image(self):
        self.original_img = None
        self.processed_img = None
        self.img_path = None
        if self.img_canvas1:
            self.img_canvas1.delete("all")
        if self.img_canvas2:
            self.img_canvas2.delete("all")

    def display_image(self, img, canvas):
        if img is None or canvas is None:
            return
        # Ensure image is in BGR; if single channel convert to 3-channel for display
        if len(img.shape) == 2:
            img_rgb = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
        else:
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img_pil = Image.fromarray(img_rgb)
        # Fit to canvas size
        canvas_width = canvas.winfo_width() or int(canvas['width'])
        canvas_height = canvas.winfo_height() or int(canvas['height'])
        img_pil.thumbnail((canvas_width, canvas_height), Image.LANCZOS)
        img_tk = ImageTk.PhotoImage(img_pil)
        canvas.delete("all")
        canvas.create_image(0, 0, anchor='nw', image=img_tk)
        canvas.image = img_tk

    def save_image(self):
        if self.processed_img is None:
            print("No image to save.")
            return

        # Create minimal QApplication if not already existing
        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)

        # Suggest results folder
        if not os.path.exists("results"):
            os.makedirs("results")
        default = os.path.join("results", "processed.jpg")

        file_path, _ = QFileDialog.getSaveFileName(
            None,
            "Save Image",
            default,
            "JPEG Image (*.jpg);;PNG Image (*.png);;BMP Image (*.bmp);;TIFF Image (*.tif *.tiff)"
        )

        if file_path:
            img_to_save = self.processed_img
            # Convert BGR to RGB if needed
            if len(img_to_save.shape) == 3 and img_to_save.shape[2] == 3:
                img_to_save = cv2.cvtColor(img_to_save, cv2.COLOR_BGR2RGB) if False else img_to_save
            cv2.imwrite(file_path, img_to_save)
            print("Image saved to", file_path)

    def save_undo_state(self):
        if self.processed_img is not None:
            self.undo_stack.append(self.processed_img.copy())
            # clear redo when new action
            self.redo_stack.clear()

    def undo_action(self):
        if self.undo_stack:
            self.redo_stack.append(self.processed_img.copy())
            self.processed_img = self.undo_stack.pop()
            self.display_image(self.processed_img, self.img_canvas2)

    def redo_action(self):
        if self.redo_stack:
            self.undo_stack.append(self.processed_img.copy())
            self.processed_img = self.redo_stack.pop()
            self.display_image(self.processed_img, self.img_canvas2)
