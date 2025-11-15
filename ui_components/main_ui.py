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

        # Main window settings
        self.root.title("Medical Image Tool")
        self.root.geometry("1200x800")
        self.root.configure(bg="#F5F5F5")

        self.setup_ui()

    def setup_ui(self):

        # ---------------- TOP CONTROL BAR ----------------
        top_frame = tk.Frame(self.root, bg="#F5F5F5")
        top_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=8)

        upload_btn = CustomButtonMain(top_frame, text="Upload Image",
                                      command=self.file_handler.upload_image)
        upload_btn.pack(side=tk.LEFT, padx=6)

        save_btn = CustomButtonMain(top_frame, text="Save Image",
                                    command=self.file_handler.save_image)
        save_btn.pack(side=tk.LEFT, padx=6)

        undo_btn = SmallButton(top_frame, text="Undo",
                               command=self.file_handler.undo_action)
        undo_btn.pack(side=tk.RIGHT, padx=6)

        redo_btn = SmallButton(top_frame, text="Redo",
                               command=self.file_handler.redo_action)
        redo_btn.pack(side=tk.RIGHT, padx=6)

        # ---------------- LEFT SIDEBAR ----------------
        sidebar = ttk.Notebook(self.root, width=200)  # thin sidebar
        sidebar.pack(side=tk.LEFT, fill="y", padx=8, pady=8)
        self.sidebar = sidebar

        # ---------------- IMAGE DISPLAY AREA ----------------
        img_frame = tk.Frame(self.root, bg="#FFFFFF")
        img_frame.pack(side=tk.TOP, fill="both", expand=True, padx=8, pady=8)

        # Configure grid to make canvases resize proportionally
        img_frame.rowconfigure(0, weight=1)
        img_frame.columnconfigure(0, weight=1)
        img_frame.columnconfigure(1, weight=1)

        # Original Image Canvas
        self.file_handler.img_canvas1 = tk.Canvas(img_frame, bg="white", bd=1, highlightthickness=1)
        self.file_handler.img_canvas1.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        # Processed Image Canvas
        self.file_handler.img_canvas2 = tk.Canvas(img_frame, bg="white", bd=1, highlightthickness=1)
        self.file_handler.img_canvas2.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

        # ---------------- METADATA PANEL ----------------
        metadata_frame = tk.Frame(self.root, bg="#F0F0F0", bd=1, relief="sunken")
        metadata_frame.pack(side=tk.TOP, fill="x", padx=8, pady=(0,8))

        self.file_handler.metadata_label = tk.Label(metadata_frame, text="No image loaded", anchor="w", justify="left")
        self.file_handler.metadata_label.pack(fill="x", padx=5, pady=5)
