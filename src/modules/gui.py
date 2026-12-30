import customtkinter as ctk

class ListYearFrame(ctk.CTkScrollableFrame):
    def __init__(self, master, deleteYear):
        super().__init__(master, label_text="Years")
        self.rows:list = []
        self.deleteBtn:list = []

    def show(self, yearFiles:list[str]):
        # Clear the frame view
        for row in self.rows:
            row.destroy()
        self.rows = []
        self.deleteBtn = []

        # Repolulate the frame with updated data
        for index, yearFile in enumerate(yearFiles):
            # Create a new frame for each item in the scrollable frame
            row = ctk.CTkFrame(self)
            row.grid(row=index, column=0, padx=5, pady=(5,0), sticky="ew")
            row.grid_columnconfigure(0, weight=0)
            # Create label for this new frame
            label = ctk.CTkLabel(row, text=yearFile, anchor="w") # TODO -- Make sure to make text simply the year
            label.grid(row=0, column=0, padx=10, pady=5)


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

class StartWindow(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Financial Tracker")
        self.geometry("1000x1000")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.addYearFrame = AddYearFrame(self, onAddYear = self.onAddYear)
        self.addYearFrame.grid(row=0, column=0, padx=20, pady=(20,10), sticky="ew")
        # self.inputFrame = InputFrame(self, on_add = self.onAddYear)

        self.yearFiles = []

    def onAddYear(self, year:str):
        yearFile:str = f"./files/{year}.csv"
        if yearFile in self.yearFiles:
            # Add error message
            return
        self.yearFiles.append(yearFile)

    def onDeleteYear(self, index:int):
        return
