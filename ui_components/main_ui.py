# ui_components/main_ui.py
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import customtkinter as ctk
from .custom_buttons import CustomButtonMain, SmallButton, ActionButton

class MainUI:
    def __init__(self, root, file_handler):
        self.root = root
        self.file_handler = file_handler
        self.root.title("Medical Image Tool")
        self.root.geometry("1200x800")
        self.root.configure(bg='#F5F5F5')
        self.setup_ui()

    def setup_ui(self):
        # Top control frame
        top_frame = tk.Frame(self.root, bg='#F5F5F5')
        top_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=8)

        upload_btn = CustomButtonMain(top_frame, text="Upload Image", command=self.file_handler.upload_image)
        upload_btn.pack(side=tk.LEFT, padx=6)

        save_btn = CustomButtonMain(top_frame, text="Save Image", command=self.file_handler.save_image)
        save_btn.pack(side=tk.LEFT, padx=6)

        undo_btn = SmallButton(top_frame, text="Undo", command=self.file_handler.undo_action)
        undo_btn.pack(side=tk.RIGHT, padx=6)
        redo_btn = SmallButton(top_frame, text="Redo", command=self.file_handler.redo_action)
        redo_btn.pack(side=tk.RIGHT, padx=6)

        # Left sidebar (tabs)
        sidebar = ttk.Notebook(self.root)
        sidebar.pack(side=tk.LEFT, fill='y', padx=8, pady=8)

        # Create canvases for original and processed images
        img_frame = tk.Frame(self.root, bg='#FFFFFF')
        img_frame.pack(side=tk.TOP, padx=8, pady=8, anchor='n')

        self.file_handler.img_canvas1 = tk.Canvas(img_frame, width=560, height=560, bg='white', bd=1, highlightthickness=1)
        self.file_handler.img_canvas1.pack(side=tk.LEFT, padx=5, pady=5)

        self.file_handler.img_canvas2 = tk.Canvas(img_frame, width=560, height=560, bg='white', bd=1, highlightthickness=1)
        self.file_handler.img_canvas2.pack(side=tk.RIGHT, padx=5, pady=5)

        self.sidebar = sidebar
