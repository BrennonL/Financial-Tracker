import customtkinter as ctk



def sayHi():
  print("Hello there")

class Window():
  def __init__(self):
    self.app = ctk.CTk()
    self.app.geometry("700x900")
    self.yearBtns:list[ctk.CTkButton] = []

  def createWindow(self):
    addYearBtn = ctk.CTkButton(
      self.app, text="Add Year", command=self._addYearBtn
    )
    addYearBtn.pack(padx=20,pady=20)

  def closeLoop(self):
    self.app.mainloop()

  def _addYearBtn(self):
    newYearBtn = ctk.CTkButton(
      self.app, text="New Year", command = sayHi
    )
    newYearBtn.pack(padx=30, pady=30)
