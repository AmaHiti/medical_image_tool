# ui_components/main_ui.py
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import customtkinter as ctk
from .custom_buttons import CustomButtonMain, SmallButton

class ScrollableTab(tk.Frame):
    """ Scrollable frame for sidebar tabs """
    def __init__(self, parent, bg="#2c2c2c", *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.canvas = tk.Canvas(self, bg=bg, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg=bg)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0,0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

class MainUI:
    def __init__(self, root, file_handler):
        self.root = root
        self.file_handler = file_handler

        self.root.title("Medical Image Tool – Radiology Suite")
        self.root.geometry("1200x800")
        self.root.configure(bg="#1c1c1c")

        # Keyboard shortcuts
        self.root.bind("<Control-o>", lambda e: self.file_handler.upload_image())
        self.root.bind("<Control-s>", lambda e: self.file_handler.save_image())
        self.root.bind("<Control-z>", lambda e: self.file_handler.undo_action())
        self.root.bind("<Control-y>", lambda e: self.file_handler.redo_action())

        self.setup_ui()

    def setup_ui(self):
        # ---------------- TOP BAR ----------------
        top_frame = tk.Frame(self.root, bg="#333333")
        top_frame.pack(side=tk.TOP, fill="x", padx=10, pady=8)

        CustomButtonMain(top_frame, text="Upload Image", command=self.file_handler.upload_image).pack(side=tk.LEFT, padx=6)
        CustomButtonMain(top_frame, text="Save Image", command=self.file_handler.save_image).pack(side=tk.LEFT, padx=6)
        SmallButton(top_frame, text="Undo", command=self.file_handler.undo_action).pack(side=tk.RIGHT, padx=6)
        SmallButton(top_frame, text="Redo", command=self.file_handler.redo_action).pack(side=tk.RIGHT, padx=6)

        # ---------------- LEFT SIDEBAR ----------------
        sidebar = tk.Frame(self.root, bg="#1c1c1c")
        sidebar.pack(side=tk.LEFT, fill="y", padx=8, pady=8)

        # ---- Top Topic Label ----
        title_label = tk.Label(sidebar, text="MedVisPro",
                               font=("Arial", 20, "bold"), bg="#1c1c1c", fg="white")
        title_label.pack(pady=(0,10))

        self.sidebar_notebook = ttk.Notebook(sidebar)
        self.sidebar_notebook.pack(fill="both", expand=True)
        self.sidebar = self.sidebar_notebook

        # ---------------- IMAGE DISPLAY AREA ----------------
        img_frame = tk.Frame(self.root, bg="black")
        img_frame.pack(side=tk.TOP, fill="both", expand=True, padx=8, pady=8)
        img_frame.rowconfigure(0, weight=1)
        img_frame.columnconfigure(0, weight=1)
        img_frame.columnconfigure(1, weight=1)

        # Image Canvases
        self.file_handler.img_canvas1 = tk.Canvas(img_frame, bg="white", bd=1, highlightthickness=1)
        self.file_handler.img_canvas1.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        self.file_handler.img_canvas2 = tk.Canvas(img_frame, bg="white", bd=1, highlightthickness=1)
        self.file_handler.img_canvas2.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

        # ---- Labels under Canvases ----
        tk.Label(img_frame, text="Original", bg="black", fg="white").grid(row=1, column=0, pady=(2,8))
        tk.Label(img_frame, text="Processed", bg="black", fg="white").grid(row=1, column=1, pady=(2,8))

        # ---------------- METADATA PANEL ----------------
        metadata_frame = tk.Frame(self.root, bg="#333333", bd=1, relief="sunken")
        metadata_frame.pack(side=tk.TOP, fill="x", padx=8, pady=(0,8))
        self.file_handler.metadata_label = tk.Label(metadata_frame, text="No image loaded",
                                                    anchor="w", justify="left",
                                                    bg="#333333", fg="white")
        self.file_handler.metadata_label.pack(fill="x", padx=5, pady=5)

        # ---------------- OVERLAY HISTOGRAM PANEL ----------------
        self.hist_frame = tk.Frame(self.root, bg="#444444", bd=1, relief="sunken")
        self.hist_frame.pack(side=tk.TOP, fill="x", padx=8, pady=8)

        # ---------------- STATUS BAR ----------------
        self.status_bar = tk.Label(self.root, text="Ready", bd=1, relief="sunken",
                                   anchor="w", bg="#222222", fg="white")
        self.status_bar.pack(side="bottom", fill="x")
        self.file_handler.status_bar = self.status_bar  # Link for automatic updates
