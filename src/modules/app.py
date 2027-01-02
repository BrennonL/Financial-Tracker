import customtkinter as ctk
from modules.select_page import SelectWindow
from modules.year_page import YearWindow

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Financial Tracker")
        self.geometry("1000x1000")
        self.columnconfigure(0, weight=1)
        self.selectWindow = SelectWindow(self, self.openYearWindow)
        self.selectWindow.grid(
            row=0, column=0, padx=20, pady=20, sticky="ew"
        )

    def openYearWindow(self, year:str):
        """
        Open the year page where months can be viewed
        :param year: A string denoting the year file to be opened. E.g. "2024"
        """
        self.selectWindow.grid_remove()
        self.yearWindow = YearWindow(self, year, self.openSelectWindow)
        self.yearWindow.grid(
            row=0, column=0, padx=20, pady=20, sticky="nsew"
        )

    def openSelectWindow(self):
        """Open page to select and manage year databases"""
        self.yearWindow.grid_forget()
        self.selectWindow.grid(
            row=0, column=0, padx=20, pady=20, sticky="ew"
        )
