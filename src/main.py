
from modules.database import Database
from modules.gui import StartWindow
import datetime
import pandas as pd
# import tkinter as tk
# import customtkinter


def main():
    # app = customtkinter.CTk()
    # app.title("Greeting")
    # app.geometry("360x180")
    # app.mainloop()
    app = StartWindow()
    app.mainloop()


if __name__ == "__main__":
  main()
