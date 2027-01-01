import customtkinter as ctk
from tkinter import messagebox

from numpy._core.umath import rad2deg

class ListYearFrame(ctk.CTkScrollableFrame):
    def __init__(self, master, deleteYear, openYear):
        super().__init__(master, label_text="Years")
        self.rows:list = []
        self.deleteBtns:list = []
        # Button functions
        self.deleteYear = deleteYear
        self.openYear = openYear


    def show(self, years:list[str]):
        # Clear the frame view
        for row in self.rows:
            row.destroy()
        self.rows = []
        self.deleteBtns = []

        # Repolulate the frame with updated data
        for index, year in enumerate(years):
            # Create a new frame for each item in the scrollable frame
            row = ctk.CTkFrame(self)
            row.grid(row=index, column=0, padx=5, pady=(5,0), sticky="ew")
            row.grid_columnconfigure(0, weight=0)
            # Create label for this new frame
            label = ctk.CTkLabel(row, text=year, anchor="w") # TODO -- Make sure to make text simply the year
            label.grid(row=0, column=0, padx=10, pady=5, sticky="ew")
            # Delete button
            deleteBtn = ctk.CTkButton(
                row,
                text="X",
                command=lambda index=index: self.deleteYear(index)
            )
            deleteBtn.grid(row=0, column=1, padx=5, pady=5, sticky="e")
            goToBtn = ctk.CTkButton(
                row,
                text= "Open",
                command=lambda year=year: self.openYear(year)
            )
            goToBtn.grid(row=0, column=2, padx=5, pady=5, sticky="e")
            self.rows.append(row)
            self.deleteBtns.append(deleteBtn)


class AddYearFrame(ctk.CTkFrame):
    def __init__(self, master, onAddYear):
        # super().__init__(master, fig_color="#C5D1EB")
        super().__init__(master, fg_color="transparent")
        self.entry = ctk.CTkEntry(
            self, placeholder_text = "Secify year (e.g. 2024)"
        )
        self.entry.grid(row=0, column=0, padx=(0,10), sticky="ew")
        # self.entry.bind("<Return>", lambda event: self.addYear())
        self.button = ctk.CTkButton(
            self, text="Add Year", width=80, command=self.addYear
        )
        self.button.grid(row=0, column=1)
        self.onAddYear = onAddYear

    def addYear(self):
        year:str = self.entry.get().strip()
        if year:
            print(year)
            self.onAddYear(year)

# class SelectWindow(ctk.CTkFrame):
class SelectWindow(ctk.CTkFrame):
    def __init__(self, master, openYearPage):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.addYearFrame = AddYearFrame(self, onAddYear = self.addYear)
        self.addYearFrame.grid(row=0, column=0, padx=0, pady=0, sticky="ew")
        self.listYearFrame = ListYearFrame(
            self, deleteYear=self.deleteYear, openYear=openYearPage
        )
        self.listYearFrame.grid(row=1, column=0, pady=(20,10), sticky="nsew")
        self.years = []

    def addYear(self, year:str):
        if year in self.years:
            messagebox.showerror(
                "Error", "Can't add multiple files for the same year.",
                parent=self
            )
            return
        self.years.append(year)
        self.updateListYears()

    def deleteYear(self, index:int):
        del self.years[index]
        self.updateListYears()

    def updateListYears(self):
        self.listYearFrame.show(self.years)
