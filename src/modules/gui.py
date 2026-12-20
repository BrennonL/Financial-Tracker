import customtkinter as ctk



class addYearFrame(ctk.CTkFrame):
  def __init__(self, master, onAddYear):
    super().__init__(self, fig_color="#C5D1EB")
    self.entry = ctk.CTkEntry(
      self, placeholder_text = "Secify year (e.g. 2024)"
    )
    self.button = ctk.CTkButton(
      self, text="Add Year", width=80, command=self.addYear
    )

  def addYear(self):
    year:str = self.entry.get().strip()
    if year:
      print("Hello there")
      self.onAddYear(year)

class StartWindow(ctk.CTk):
  def __init__(self):
    super().__init__()

    self.title = "Financial Tracker"
    self.geometry("700x900")

    self.yearFiles = []

  def onAddYear(self, year:str):
    if year in self.years:
      print("")
      return

