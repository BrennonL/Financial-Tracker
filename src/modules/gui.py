import customtkinter as ctk


class InputFrame(ctk.CTkFrame):
    """Entry and button for a new note. It does not know where notes are stored, it only calls on_add."""

    def __init__(self, master, on_add):
        super().__init__(master, fg_color="transparent")
        self.on_add = on_add
        self.grid_columnconfigure(0, weight=1)

        self.entry = ctk.CTkEntry(self, placeholder_text="New note")
        self.entry.grid(row=0, column=0, padx=(0, 10), sticky="ew")
        self.entry.bind("<Return>", lambda event: self.add())
        self.button = ctk.CTkButton(self, text="Add", width=80, command=self.add)
        self.button.grid(row=0, column=1)

    def add(self):
        text = self.entry.get().strip()
        if text:
            self.on_add(text)
            self.entry.delete(0, "end")

class addYearFrame(ctk.CTkFrame):
  def __init__(self, master, onAddYear):
    # super().__init__(master, fig_color="#C5D1EB")
    super().__init__(self, fig_color="transparent")
    self.entry = ctk.CTkEntry(
      self, placeholder_text = "Secify year (e.g. 2024)"
    )
    self.entry.grid()
    self.entry.bind()
    self.button = ctk.CTkButton(
      self, text="Add Year", width=80, command=self.addYear
    )
    self.button.grid()
    self.onAddYear = onAddYear

  def addYear(self):
    year:str = self.entry.get().strip()
    if year:
      print("Hello there")
      self.onAddYear(year)

class StartWindow(ctk.CTk):
  def __init__(self):
    super().__init__()

    self.title = "Financial Tracker"
    self.geometry("1000x1000")

    self.addYearFrame = addYearFrame(self, onAddYear = self.onAddYear)
    # self.inputFrame = InputFrame(self, on_add = self.onAddYear)

    self.yearFiles = []

  def onAddYear(self, year:str):
    if year in self.yearFiles:
      return
