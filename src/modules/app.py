import customtkinter as ctk
from modules.select_page import SelectWindow

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Financial Tracker")
        self.geometry("1000x1000")
        self.columnconfigure(0, weight=1)
        self.selectWindow = SelectWindow(self)
        self.selectWindow.grid(
            row=0, column=0, padx=20, pady=20, sticky="ew"
        )
