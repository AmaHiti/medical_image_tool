# ui_components/custom_buttons.py
import customtkinter as ctk

# Colors
black = 'BLACK'
white = 'WHITE'
color_1 = '#F5F5F5'
color_2 = 'WHITE'
color_3 = '#5C2FC2'
color_4 = '#FFC700'
color_5 = '#FFDB00'
color_6 = '#c7defa'
color_7 = '#FF0080'
color_8 = '#FF0080'
color_9 = '#FF4191'
color_10 = '#FF6600'
color_11 = '#FF885B'
color_12 = '#7B66FF'
lGray = '#989898'

class CustomButtonMain(ctk.CTkButton):
    def __init__(self, parent, text, command, image=None):
        super().__init__(parent, text=text, command=command, image=image, compound="left")
        self.configure(fg_color=color_3, text_color=white, corner_radius=12, width=160, height=36)

class SmallButton(ctk.CTkButton):
    def __init__(self, parent, text, command):
        super().__init__(parent, text=text, command=command)
        self.configure(fg_color=color_7, text_color=white, corner_radius=12, width=90, height=30, font=('Arial', 11, 'bold'))

class ActionButton(ctk.CTkButton):
    def __init__(self, parent, text, command):
        super().__init__(parent, text=text, command=command)
        self.configure(fg_color=color_4, text_color=black, hover_color=color_5, corner_radius=12, width=200, height=36)
